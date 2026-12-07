# Vývoj a vydání / Development and publishing

## Česky

Hra je statická aplikace v JavaScriptu a WebGL. Plné varianty jsou v `iron-sector/` a `havran-apple-silicon/`. První mise je v `havran-5-3-demo/`. Změny společné logiky ověř v obou variantách a samostatném demu.

### Ověření

S Node.js 20+ spusť `node havran-tests-5-3/run-tests.cjs`. Výkonnostní sada a její podmínky jsou v [metodice měření](havran-tests-5-3/PERFORMANCE-5-3.md). Historické protokoly zachycují vydanou verzi 5.3. Funkční testy zapisují protokoly do složky testů.

Příkaz `python3 scripts/test_package_release.py` sestaví balíčky v dočasné složce a zkontroluje vstupní stránky, návody pro jednotlivé varianty, místní odkazy, obsah kampaně a kontrolní součty. Již sestavené ZIPy ověříš příkazem `python3 scripts/test_package_release.py --dist dist`.

### Distribuce

Příkaz `python3 scripts/package_release.py` vytvoří ZIPy a kontrolní součty do `dist/`. Každý hráčský ZIP má kořenový `index.html`. Samostatné varianty obsahují vlastní český i anglický návod. Kampaň zahrnuje obě varianty i první misi jako demo. Odkazy na nepřibalené vývojové soubory v hráčském balíčku vedou na GitHub; samotné hraní funguje offline. Kompletní balíček navíc obsahuje testy a sestavovací skripty.

Jediný workflow [Publish HAVRAN](.github/workflows/publish.yml) se spouští při push do `main` nebo ručně přes GitHub Actions. Ověří funkční sady, sestaví a zkontroluje distribuční ZIPy, aktualizuje přílohy existujícího vydání `v5.3.0` a nasadí web na GitHub Pages. Veřejný web se sestavuje příkazem `python3 scripts/build_site.py`. V Settings → Pages musí být jako zdroj vybráno GitHub Actions.

Návštěvníci GitHubu získají balíčky přes Releases. Hráčský web používá relativní odkazy, takže funguje i pod projektovou cestou `/havran-iron-sector/`.

## English

The game is a static JavaScript and WebGL application. The full editions are in `iron-sector/` and `havran-apple-silicon/`; the standalone first mission is in `havran-5-3-demo/`. Verify shared gameplay changes in both editions and the demo.

### Verification

With Node.js 20+, run `node havran-tests-5-3/run-tests.cjs`. The [performance methodology](havran-tests-5-3/PERFORMANCE-5-3.md) explains the separate browser benchmark and its conditions. Retained measurements describe release 5.3. Functional tests write their reports into the test directory.

Run `python3 scripts/test_package_release.py` to build temporary downloads and check entry points, edition-specific guides, local links, campaign contents and checksums. To verify existing downloads, run `python3 scripts/test_package_release.py --dist dist`.

### Distribution

Run `python3 scripts/package_release.py` to create ZIPs and checksums in `dist/`. Each player ZIP has a root `index.html`. Standalone editions include their own Czech and English instructions. The campaign includes both editions and the first-mission demo. Links to omitted development files open GitHub; gameplay itself works offline. The complete package additionally includes tests and build scripts.

The single [Publish HAVRAN](.github/workflows/publish.yml) workflow runs on pushes to `main` or manual dispatch through GitHub Actions. It runs functional tests, builds and checks release ZIPs, updates assets on the existing `v5.3.0` release and deploys GitHub Pages. Build the public website locally with `python3 scripts/build_site.py`. Select GitHub Actions as the source in Settings → Pages.

Players download packages from Releases. Relative website links also work under the project path `/havran-iron-sector/`.
