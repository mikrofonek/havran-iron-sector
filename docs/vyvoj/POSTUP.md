# Technický přehled vývoje

Hra používá JavaScript a vlastní WebGL vykreslování. Iterativní vývoj s AI doprovázelo ověřování herních funkcí a rozšiřování automatizovaných kontrol.

## Verze

- [Revize 4.8](havran-revize-skills-v48.md) řeší validaci dat, start a přenos postupu.
- [Verze 5.0](havran-zmeny-5-0.md) rozšířila výzbroj, kolize a povinné nálezy.
- [Verze 5.1](havran-zmeny-5-1.md) upravila grafiku, nastavení a taktiku stráží.
- [Verze 5.2](havran-zmeny-5-2.md) zjednodušila trasy a zpřesnila ovládání navigace a efekty.
- [QA 5.3](../../havran-tests-5-3/QA-5-3.md) dokumentuje ověření pohyblivých bossů, všech patnácti misí a obou variant.

Historické dokumenty popisují chování příslušného vydání. [Metodika testování](../TESTOVANI.md) a [návod](../HRANI.md) pokrývají aktuální verzi.

## Ověření

Pro verzi 5.3 prošlo 210 automatizovaných UAT případů, 140 regresních scénářů v každé variantě a 120 krátkých měření výkonu. Protokoly uvádějí prostředí a omezení. Sady v Node používají skutečnou herní logiku s řízenými vstupy. Prohlížečový běh doplňuje reálné WebGL a měření intervalů snímků.

[Zdrojové soubory Classic](../../iron-sector/) · [Apple Silicon](../../havran-apple-silicon/) · [Testy](../../havran-tests-5-3/)
