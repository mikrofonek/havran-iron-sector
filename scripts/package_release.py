"""Build runnable HAVRAN 5.3 downloads from this checkout."""
from pathlib import Path
from html import escape
from html.parser import HTMLParser
import hashlib
import posixpath
import re
from urllib.parse import unquote, urlsplit
import zipfile

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'dist'
VARIANTS = ('iron-sector', 'havran-apple-silicon')
PUBLIC_REPO = 'https://github.com/mikrofonek/havran-iron-sector'
MARKDOWN_LINK = re.compile(r'(!?\[[^\]]*\]\()([^\s)]+)([^)]*\))')


class HTMLLinks(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []

    def handle_starttag(self, tag, attributes):
        self.links.extend(value for name, value in attributes
                          if name in ('href', 'src') and value)


def local_target(document, link):
    parts = urlsplit(link)
    if parts.scheme or parts.netloc or not parts.path:
        return None
    return posixpath.normpath(posixpath.join(posixpath.dirname(document), unquote(parts.path)))


def has_target(files, target):
    return target in files or any(name.startswith(target.rstrip('/') + '/') for name in files)


def document_links(name, content):
    if name.endswith('.md'):
        return [match[1] for match in MARKDOWN_LINK.findall(content.decode('utf-8'))]
    if name.endswith('.html'):
        parser = HTMLLinks()
        parser.feed(content.decode('utf-8'))
        return parser.links
    return []


def validate_links(files):
    for name, content in files.items():
        for link in document_links(name, content):
            target = local_target(name, link)
            if target is not None and not has_target(files, target):
                raise ValueError(f'Broken local link: {name} -> {link}')


def online_development_links(files):
    """Keep player downloads small; link omitted development files to GitHub."""
    result = dict(files)
    for name, content in files.items():
        if not name.endswith('.md'):
            continue

        def replace(match):
            link = match[2]
            target = local_target(name, link)
            if target is None or has_target(files, target):
                return match[0]
            source = (ROOT / target).resolve()
            if not source.is_relative_to(ROOT.resolve()) or not source.exists():
                raise ValueError(f'Unknown documentation target: {name} -> {link}')
            kind = 'tree' if source.is_dir() else 'blob'
            parts = urlsplit(link)
            suffix = ('?' + parts.query if parts.query else '') + ('#' + parts.fragment if parts.fragment else '')
            return f'{match[1]}{PUBLIC_REPO}/{kind}/main/{target}{suffix}{match[3]}'

        result[name] = MARKDOWN_LINK.sub(replace, content.decode('utf-8')).encode('utf-8')
    return result


def edition_readme(folder, label, english=False):
    if english:
        return f'''# HAVRAN / Iron Sector — {label}

[Česky](README.md) · English

This download contains the {label} edition of the fifteen-mission campaign.
It runs in a desktop browser with WebGL; use a keyboard and mouse. The game is in Czech.

1. Extract the entire ZIP, keeping the directory structure.
2. Open [index.html](index.html), then choose Start game.
3. You can also open [{folder}/index.html]({folder}/index.html) directly.

The extracted game works offline. WASD moves, mouse looks, click attacks,
E collects or interacts, I opens inventory, R reloads and Esc pauses.
Start with the knife, defeat the first guard and collect its pistol with E.

[Player guide]({PUBLIC_REPO}/blob/main/docs/PLAYING.en.md) ·
[AI-assisted development and tests]({PUBLIC_REPO}/blob/main/docs/DEVELOPMENT.en.md)

The full guides above are online. [Quick instructions]({folder}/CTI-ME.txt),
[credits]({folder}/CREDITS.txt), [art provenance]({folder}/ART-NOTES.md)
and the [licence](LICENSE) are included in this archive.
'''.encode('utf-8')
    return f'''# HAVRAN / Iron Sector — {label}

Česky · [English](README.en.md)

Tento balíček obsahuje variantu {label} s patnácti misemi.
Hra běží v počítačovém prohlížeči s WebGL a vyžaduje klávesnici a myš.

1. Rozbal celý ZIP a zachovej strukturu složek.
2. Otevři [index.html](index.html) a zvol Spustit hru.
3. Hru lze otevřít také přímo přes [{folder}/index.html]({folder}/index.html).

Rozbalená hra funguje offline. WASD ovládá pohyb, myš rozhlížení, klik útok,
E sbírání a interakci, I inventář, R přebíjení a Esc pauzu.
Začni s nožem, poraz první stráž a její pistoli seber klávesou E.

[Podrobný návod]({PUBLIC_REPO}/blob/main/docs/HRANI.md) ·
[Spolupráce s AI a testování]({PUBLIC_REPO}/blob/main/docs/vyvoj/POSTUP.md)

Podrobné příručky výše jsou online. [Stručný návod]({folder}/CTI-ME.txt),
[kredity]({folder}/CREDITS.txt), [původ grafiky]({folder}/ART-NOTES.md)
a [licence](LICENSE) jsou přibalené.
'''.encode('utf-8')


def edition_launcher(folder, label):
    return f'''<!doctype html>
<html lang="cs"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>HAVRAN / Iron Sector — {escape(label)}</title>
<style>html{{color-scheme:dark}}body{{margin:0;background:#111817;color:#ebe7dc;font:18px/1.6 system-ui,sans-serif}}main{{max-width:680px;margin:10vh auto;padding:24px}}a{{color:#e5bd7b}}.play{{display:inline-block;margin:16px 0;padding:12px 24px;background:#e5bd7b;color:#111817;font-weight:700;text-decoration:none}}a:focus-visible{{outline:3px solid white;outline-offset:4px}}</style>
<main><p>HAVRAN / IRON SECTOR · {escape(label)}</p><h1>Připraven na misi?</h1>
<p>Rozbalenou hru můžeš hrát offline. Použij počítačový prohlížeč s WebGL, klávesnici a myš.</p>
<a class="play" href="{folder}/index.html">Spustit hru / Start game</a>
<p lang="en">Play this edition offline in a desktop browser with WebGL, a keyboard and a mouse. The game is in Czech.</p>
<p><a href="README.md">Český návod</a> · <a href="README.en.md" lang="en">English instructions</a> · <a href="{folder}/CREDITS.txt">Kredity / Credits</a></p>
</main></html>'''.encode('utf-8')


def files_in(folder):
    return {p.relative_to(ROOT).as_posix(): p.read_bytes()
            for p in (ROOT / folder).rglob('*')
            if p.is_file() and '.DS_Store' != p.name and '__pycache__' not in p.parts}


def archive(name, files):
    validate_links(files)
    target = OUT / name
    with zipfile.ZipFile(target, 'w', zipfile.ZIP_DEFLATED, compresslevel=6) as output:
        for path, content in sorted(files.items()):
            output.writestr(path, content)
    with zipfile.ZipFile(target) as check:
        if check.testzip() is not None:
            raise ValueError(f'Corrupt archive: {name}')
    print(f'Built {name} ({target.stat().st_size} bytes)')


def main():
    OUT.mkdir(exist_ok=True)
    common = {name: (ROOT / name).read_bytes()
              for name in ('LICENSE', 'README.md', 'README.en.md', 'CONTRIBUTING.md')}
    campaign = dict(common)
    campaign['index.html'] = (ROOT / 'index.html').read_bytes()
    campaign['index-en.html'] = (ROOT / 'index-en.html').read_bytes()
    campaign.update(files_in('media'))
    campaign.update(files_in('docs'))
    for folder, label in zip(VARIANTS, ('classic', 'gpu')):
        game = files_in(folder)
        edition = 'Classic' if label == 'classic' else 'Apple Silicon GPU'
        archive(f'havran-5-3-{label}.zip', {
            **game, 'LICENSE': common['LICENSE'],
            'README.md': edition_readme(folder, edition),
            'README.en.md': edition_readme(folder, edition, english=True),
            'index.html': edition_launcher(folder, edition),
        })
        campaign.update(game)
    campaign.update(files_in('havran-5-3-demo'))
    archive('havran-5-3-kampan.zip', online_development_links(campaign))
    demo = {str(Path(name).relative_to('havran-5-3-demo')): data
            for name, data in files_in('havran-5-3-demo').items()}
    demo['LICENSE'] = common['LICENSE']
    archive('havran-5-3-demo-html5.zip', demo)
    complete = {**campaign, **files_in('havran-5-3-demo'), **files_in('havran-tests-5-3'),
                **files_in('scripts'), **files_in('.github'),
                'CHANGELOG.md': (ROOT / 'CHANGELOG.md').read_bytes()}
    archive('havran-5-3-komplet.zip', complete)
    sums = []
    for name in ('classic', 'gpu', 'kampan', 'demo-html5', 'komplet'):
        filename = f'havran-5-3-{name}.zip'
        sums.append(hashlib.sha256((OUT / filename).read_bytes()).hexdigest() + '  ' + filename)
    (OUT / 'SHA256SUMS.txt').write_text('\n'.join(sums) + '\n')


if __name__ == '__main__':
    main()
