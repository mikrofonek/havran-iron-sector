# Jak vznikal HAVRAN a jak jsem pracoval s AI

Česky · [English](../DEVELOPMENT.en.md)

Projekt jsem vedl jako autor zadání a průběžný tester. Určoval jsem podobu hry, zkoušel jednotlivé verze a podle výsledků zpřesňoval požadavky. AI podle těchto požadavků navrhovala řešení, vytvářela a upravovala kód, připravovala část grafických podkladů a prováděla automatizované kontroly.

## Moje role a role AI

| Oblast | Moje práce | Práce AI |
| --- | --- | --- |
| Zadání a herní směr | Určování funkcí, ovládání, podoby prostředí a priorit. | Rozpracování požadavků do technického návrhu a implementace. |
| Průběžné hodnocení | Hraní prototypu, posuzování srozumitelnosti, vzhledu a chování hry. | Analýza připomínek, hledání příčin a úpravy kódu. |
| Zpětná vazba | Popis konkrétního problému a označování míst na snímcích hry. | Převod připomínek do změn modelů, rozhraní, mechanik a vykreslování. |
| Ověřování | Určování očekávaného chování a požadování kontrol po opravách. | Příprava a spouštění automatizovaných sad, měření a zaznamenání výsledků. |
| Zveřejnění | Určení, co má obsahovat veřejný projekt a jak jej mají hráči používat. | Příprava balíčků, dokumentace a publikační automatizace. |

## Jak probíhala jedna iterace

1. Popsal jsem požadovaný výsledek nebo problém z hraní.
2. AI navrhla a provedla změnu v implementaci.
3. Upravenou verzi jsem zkoušel a posuzoval, zda odpovídá představě a dobře se ovládá.
4. Zpětnou vazbu jsem zpřesnil podle konkrétní situace, případně pomocí snímku obrazovky.
5. Po opravě následovalo nové ověření. U změn herní logiky se rozšiřovaly také automatizované kontroly.

Postupně jsem se dostával od obecných přání ke konkrétním pravidlům: jak se má funkce ovládat, co má hráč vidět a za jakých podmínek má fungovat. Vývoj tak zahrnoval rozhodování o rozsahu, srozumitelnosti a použitelnosti jednotlivých funkcí.

## Příklady zpřesňování zadání

- **Průchodnost prostředí:** při hraní se ukázalo, že umístění nábytku musí respektovat cestu hráče. Požadavky se rozšířily o volné průchody a kolize s objekty, postavami a stěnami.
- **Orientace v mapách:** původní požadavek na členitější mapy se při hraní ukázal jako příliš složitý. Další iterace proto zkrátily hlavní trasu, zachovaly volitelné odbočky a nastavily navigaci jako ručně zapínanou pomoc.
- **Vizuální zpětná vazba:** pomocí označených snímků jsem upřesňoval velikost zbraně, proporce rukou, osvětlení a čitelnost rozhraní. Vizuální úpravy se hodnotily přímo ve hře.
- **Chování protivníků:** požadavek na chytřejší nepřátele AI rozpracovala do konkrétních mechanismů, například paměti poslední známé polohy, hledání krytu, přebíjení a pohybu bossů. Očekávané chování se následně ověřovalo.

Jde o věcné shrnutí pracovního postupu a rozhodnutí z vývoje. Podrobnosti technických změn jsou v poznámkách k jednotlivým verzím.

## Jak se ověřovaly výsledky

Moje hraní a vizuální připomínky doplňovaly automatizované testy a prohlížečové kontroly prováděné pomocí AI a vývojových nástrojů. Automatizované UAT v tomto projektu spouští skutečnou herní logiku s řízenými vstupy; jejich počet nevyjadřuje počet nezávislých lidských testerů ani ruční dohrání celé kampaně.

[Metodika testování](../TESTOVANI.md) rozlišuje funkční testy, regresi a výkonová měření. [QA zpráva](../../havran-tests-5-3/QA-5-3.md) uvádí výsledky, prostředí a omezení. Ověření se vztahuje k uvedeným scénářům a konfiguraci.

## Technický přehled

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
