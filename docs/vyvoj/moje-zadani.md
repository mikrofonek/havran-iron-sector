# Zadání hry HAVRAN pro AI

Česky · [English](zadani.en.md)

Redakčně upravený a tematicky sjednocený souhrn požadavků z vývoje. Formulace byly jazykově upraveny do podoby přehledného zadání pro AI asistenta. Dokument představuje výslednou specifikaci a příklady pracovních požadavků. Průběh spolupráce popisuje [Jak jsem pracoval s AI](POSTUP.md); skutečný stav vydání dokládají [návod](../HRANI.md) a [výsledky testů](../../havran-tests-5-3/QA-5-3.md).

## 1. Cíl a rozsah projektu

Vytvoř původní příběhovou 3D střílečku HAVRAN / Iron Sector pro počítačový prohlížeč na macOS. Zachovej samostatné varianty Classic a Apple Silicon GPU. Použij vlastní herní logiku a WebGL vykreslování. Rozbalená hra má fungovat také offline.

Navrhni patnáct navazujících misí uvnitř komplexu Vektor. Každá mise musí mít srozumitelný úkol, uzavřenou arénu, vlastního pohyblivého bosse a jasně rozpoznatelný východ. Zachovej hlavního hrdinu Viktora Ryse a návaznost příběhu s Leou.

Akceptační kritéria: obě varianty lze spustit podle návodu, příběh navazuje mezi misemi a dokončení každé mise vyžaduje splnění jejích podmínek.

## 2. Práce AI asistenta

Před změnou prozkoumej příslušnou část projektu, související požadavky a dostupné testy. Popiš očekávaný výsledek, proveď cílenou úpravu a ověř změněné chování. U nalezené chyby uveď příčinu, opravu a výsledek opakované kontroly. Rozlišuj implementované funkce, návrhy a neověřené předpoklady.

Při vývoji využij vhodné postupy ze sbírek [gamedev-skills/awesome-gamedev-agent-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills) a [Jeffallan/claude-skills](https://github.com/Jeffallan/claude-skills). Vybírej instrukce odpovídající použité technologii a řešenému úkolu.

## 3. Pohyb, ovládání a interakce

Zajisti pohyb pomocí WASD, plynulé rozhlížení myší ve všech směrech, sprint a skok mezerníkem. Klávesa E má sebrat dosažitelný předmět nebo aktivovat viditelný interaktivní prvek. Při otevření a zavření panelu správně obnov ovládání hry.

Inventář otevři klávesou I, deník klávesou J, mapu klávesou M a nastavení klávesou Esc. B zapíná baterku směřující před hráče, V otevírá zbrojnici. Navigaci přepínej klávesou N; při zahájení mise má být vypnutá. Nůž vybírej klávesou 0 nebo rolováním mezi získanými zbraněmi.

Akceptační kritéria: ovládání odpovídá návodu, formulářové prvky nevyvolávají herní akce a interakce nefunguje přes neprůchodnou stěnu.

## 4. Výzbroj, munice a boj

Zachovej rozšířený arzenál osmnácti střelných zbraní a nůž. Mise začíná s nožem. Poražený protivník může odhodit zbraň, kterou hráč sebere pomocí E. Zbraně mají odpovídající kapacitu munice, přebíjení a sbíratelné zásoby.

Uprav velikost zbraně v obraze, proporce rukou a přirozený úchop. Zpětný ráz, výstřel a přebíjení musí být čitelné. Dvouhlavňová brokovnice má vystřelit z obou hlavní současně a následně provést odpovídající přebití. Nůž má mít zřetelnou špičku a bodat dopředu ve směru míření.

Akceptační kritéria: střelba spotřebuje správné množství munice, přebití respektuje dostupnou zásobu a přepínání zbraní nevytváří chybný stav.

## 5. Protivníci a bossové

Použij prostorové 3D postavy s přiměřeným měřítkem, viditelnou zbraní a čitelnými bojovými animacemi. Navrhni vnímání hráče, reakční prodlevu, paměť poslední známé polohy, hledání cesty, práci s krytem a přebíjecí pauzy.

Protivníci nesmějí sledovat skrytý pohyb hráče přes stěny. Omez intenzitu střeleckých efektů tak, aby zůstalo prostředí přehledné. Boss se musí pohybovat v dosažitelném prostoru své arény.

Akceptační kritéria: postavy neprocházejí stěnami ani překážkami, při ztrátě výhledu pracují s poslední známou polohou a poražený boss dovolí pokračovat k východu.

## 6. Příběh, předměty a postup

Zpřístupni příběh v deníku a briefingu. Vysvětli identitu hlavního hrdiny, souvislosti mise a aktuální úkol. Pro dokončení mise vyžaduj tři příběhové nálezy, jejich kontrolu v inventáři, použití terminálu a poražení bosse.

Akceptační kritéria: neúplný úkol neumožní dokončit misi, záznamy odpovídají právě hrané kapitole a po restartu nezůstávají staré zprávy.

## 7. Mapy, vybavení a kolize

Navrhni čitelnou hlavní trasu s krátkými volitelnými odbočkami. Omez zbytečné bloudění a zachovej možnost hledání cesty. Finální kampaň má obsahovat pouze vnitřní lokace.

Umísti nábytek, rostliny a obrazy podle účelu místnosti. Zachovej přiměřené rozměry stolů a židlí; posezení orientuj do využitelného prostoru. Průchody a okolí důležitých předmětů musí zůstat volné. Kolize řeš pro stěny, vybavení i postavy.

Akceptační kritéria: všechny povinné nálezy a východ jsou dosažitelné, dekorace neblokují hlavní trasu a hráč neprojde pevnými objekty.

## 8. Grafika a rozhraní

Sjednoť průmyslový vizuální styl, zlepši osvětlení, materiály, modely a čitelnost prostředí. Zmenši rušivé části HUD a zajisti přiměřenou velikost zbraní. Ve zbrojnici zobraz náhledy výzbroje a srozumitelné ceny. Zlato musí být vizuálně rozpoznatelné.

Umožni nastavení barvy zaměřovače včetně růžové a žluté, vlastní barvy a okamžitého náhledu. Nastavení zachovej po obnovení hry. Vizuální reference z her používej jako podklad pro vlastní výtvarné řešení a uváděj jejich původ.

## 9. Zvuk a hudba

Použij odpovídající nahrávky výstřelů a přebíjení s doloženým původem. Ztiš kroky vůči ostatním efektům. Každá z patnácti misí má mít vlastní hudební motiv. Hlasitost hudby a efektů musí být ovladatelná samostatně a nastavení se musí ukládat.

Akceptační kritéria: zvukové úrovně odpovídají nastavení, přepnutí kapitoly správně změní hudbu a selhání zvuku neznemožní spuštění hry.

## 10. Ekonomika a výzvy

Nastav získávání zlata a ceny zbraní tak, aby postup vyžadoval rozhodování. Odměny nesmějí umožnit neomezené opakované získávání zlata restartem. Přidej výzvy za dokončení mise s nožem nebo základní zbraní a ověř jejich podmínky.

## 11. Výkon a kompatibilita

Optimalizuj obě varianty a zvlášť ověř chování na Apple Silicon. Před optimalizací zaznamenej výchozí podmínky, najdi úzké místo a po změně zopakuj měření. Rozlišuj intervaly snímků, čas simulace a vykreslování. Ve zprávě uveď zařízení, prohlížeč, rozlišení, scénář a délku měření.

Akceptační kritéria: změna nezhorší herní pravidla ani průchodnost, sdílené shaderové proměnné mají kompatibilní přesnost a tvrzení o výkonu odpovídají doloženým měřením.

## 12. Testy a distribuce

Připrav alespoň sto akceptačních případů, sto regresních scénářů a sto výkonových měření. Testy mají ověřovat herní chování, kolize, munici, AI, postup misemi, uložení a chybové stavy. Nálezy oprav a příslušné kontroly opakuj. Výsledky zaznamenej včetně neúspěšných nebo neprovedených případů a omezení.

Připrav funkční balíčky obou variant, návod ke spuštění a dokumentaci v češtině i angličtině. Ověř rozbalené distribuční soubory. Původ externích podkladů, referencí a použitých vývojových nástrojů uveď v dokumentaci.

## Příklad zadání jedné opravy

**Kontext:** nábytek zasahuje do hlavního průchodu místnosti.

**Úkol pro AI:** uprav umístění a rozměry dekorací tak, aby hráč mohl projít hlavní trasou a dosáhnout na povinné předměty. Zachovej funkční kolize a souvislost vybavení s místností.

**Ověření:** zkontroluj dosažitelnost nálezů i východu v obou variantách a otestuj kolizi s dotčenými objekty. Uveď změněné soubory, provedené kontroly a jejich výsledky.
