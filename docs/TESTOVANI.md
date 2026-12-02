# Metodika testování

Česky · [English](DEVELOPMENT.en.md)

Ověřování kombinuje kontrolu herních funkcí, vizuální kontrolu v prohlížeči a automatizované testy. Každá verze rozšiřovala ověření o změněné chování a zachovávala kontroly stávajících mechanik.

## Vývoj ověření mezi verzemi

| Verze | Technická změna | Kontrola |
| --- | --- | --- |
| Prototyp | WebGL vykreslování a ovládání. | Kompilace shaderů a spuštění v prohlížeči. |
| 4.8 | Validace uloženého postupu, přenos mezi variantami a odolnost při chybě zvuku. | Poškozené uložení, audio startup, viditelnost interakcí, projekce FOV a import/export. |
| 5.0 | Osmnáct střelných zbraní, nožový začátek, odhozené zbraně, kolize a inventář. | Dosažitelnost úkolů všech 15 misí, munice, přebití, kolize a jednorázové odměny. |
| 5.1 | Upravené modely, nastavení zaměřovače a taktika stráží. | Uložení nastavení, cesty a paměť AI, přebíjení a grafické stavy. |
| 5.2 | Kratší sled místností, ručně zapínaná navigace a střelecké efekty. | 13 sad pokrývajících přístupy, úkoly, ovládání N, projektily, zvuk a stávající mechaniky. |
| 5.3 | Pohybliví bossové, vnitřní komunikační stanice a rozšířené ověření. | 210 UAT případů, 140 regresních scénářů v každé variantě a 120 krátkých výkonových měření. |

Historické poznámky k vydáním a zachované protokoly jsou v [technickém přehledu](vyvoj/POSTUP.md). Pro současné hraní platí [návod 5.3](HRANI.md).

## Automatizované akceptační testy

Sedm výsledků pro každou z patnácti misí ve dvou variantách tvoří 210 případů. Scénář ověřuje briefing, první útok nožem a získání pistole, odmítnutí neúplného úkolu, důkazy a inventář, terminál a vstup do arény, souboj s bossem a východ. Používá skutečnou herní logiku a řízené vstupy v Node.

[Zdroj](../havran-tests-5-3/test-uat-53.cjs) · [Výsledky](../havran-tests-5-3/UAT-5-3.json)

## Regrese

140 scénářů se opakuje v obou variantách, celkem tedy 280 provedení. Kontrolují zbraně, nákupy, přebití po krocích aktualizace, reset a navigaci kapitol, ovládání, import starších uložení, odmítnutí neplatných dat a boj.

[Zdroj](../havran-tests-5-3/test-regression-53.cjs) · [Výstup](../havran-tests-5-3/VYSLEDKY.txt)

## Výkon v prohlížeči

120 případů tvoří 15 misí × 2 varianty × 4 scénáře. Měří se briefing, průchod s baterkou a navigací, střet se strážemi a aréna s bossem. Běží skutečný WebGL v headless Edge. Odděleně se zaznamenává interval callbacků snímků a CPU čas simulace a odeslání vykreslení.

Závěrečné měření 15. listopadu 2026 proběhlo na Apple M1 / ANGLE Metal v Edge 157 při 1440 × 900 s inicializovaným zvukem. Krátké scénáře hraní dosáhly přibližně 60 FPS a nejhorší p95 intervalu byl 16,8 ms. Briefing překresluje scénu přibližně desetkrát za sekundu. Výsledky pokrývají krátké scénáře na jednom počítači.

[Metodika a opakování](../havran-tests-5-3/PERFORMANCE-5-3.md) · [Naměřená data](../havran-tests-5-3/PERFORMANCE-5-3.json)

## Nálezy a opakované ověření

- Aktualizace po smrtícím zásahu mohla ještě sebrat předmět. Po opravě aktualizace při smrti končí.
- Restart mohl ponechat starou rádiovou zprávu. Načtení nyní vymaže zprávu i časovač.
- Dokončení mise nyní vyžaduje existujícího poraženého bosse.

[Cílené kontroly](../havran-tests-5-3/test-lifecycle-53.cjs) prošly v obou variantách. Následně bylo ověřeno 20 funkčních sad a opakovány funkční i výkonové běhy na rozbalených distribučních souborech. Počet 20 sad zahrnuje UAT a regresi.

## Spuštění

S Node.js 20+ spusť `node havran-tests-5-3/run-tests.cjs`. Samostatný výkonový běh vyžaduje Playwright a Edge podle metodiky. GitHub Actions ověřuje funkční sady před nasazením. Naměřené hodnoty z M1 jsou historickým protokolem pro uvedenou konfiguraci.
