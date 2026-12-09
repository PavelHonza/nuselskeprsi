# Zadání webu nuselskeprsi.cz

Dec 6, 2026 · @Honza Pavel

## Shrnutí

Web nuselskeprsi.cz je především domovem oficiálních pravidel karetní hry Nuselské prší, nakreslených jako procházka Nuslemi. Úvodní stránkou jsou rovnou pravidla a všech 9 kapitol je vidět hned bez kliknutí. Web stojí na dvou pilířích, hra je jen volitelný doplněk:

- **Pravidla jako infografika na úvodní stránce.** Každá kapitola pravidel má své nuselské místo a postavu, například Nuselský most, Botič nebo Divadlo Na Fidlovačce.
- **Světlá kreslená grafika Nuslí.** Ručně kreslené panorama čtvrti lehkou tušovou linkou se světlými akvarelovými plochami na krémovém papíře, plus vlastní dvorní karty a rub balíčku.
- **Volitelně: hra online.** Doplněk za vedlejším odkazem „Zahrát si“. Proti počítači ve třech obtížnostech nebo s přáteli v online místnosti přes odkaz (2–6 hráčů, volná místa doplní počítač). Obojí už funguje v prototypu.

Zdrojem pravidel je dokument „Nuselské prší – Oficiální pravidla hry“ (9 kapitol). Hraje se jen o body, bez peněz a sázek. Dostupnost domény nuselskeprsi.cz je potřeba ověřit a doménu zaregistrovat.

## Cíle a cílové skupiny

Web má nováčka naučit Nuselské prší do 5 minut a u stolu rozhodnout každý spor podle oficiálních pravidel. Hra online je jen volitelný doplněk.

1. **Naučit hru.** Infografika na úvodní stránce provede nováčka pravidly do 5 minut, bez jediného kliknutí navíc.
2. **Rozhodovat spory.** Web je referenční zdroj oficiálních pravidel s datem verze, na který se u stolu odkazuje.
3. **Propojit hru s Nuslemi.** Web funguje i jako pozvánka do čtvrti a lokální suvenýr.
4. **Volitelně si zahrát.** Pokud vznikne herní varianta, poběží bez instalace a registrace. Patří k ní i hra s přáteli přes odkaz poslaný třeba přes WhatsApp nebo Messenger.

| Skupina | Co hledá | Co jí web dá |
| --- | --- | --- |
| Parta, která Nuselské prší už hraje | rozhodnutí sporu, hru na dálku | přehledná pravidla po ruce u stolu, volitelně herní místnost přes odkaz |
| Hráči klasického prší | co je tady jinak | srovnání „co je jinak“ hned na úvodní stránce |
| Místní z Nuslí (Praha 2 a 4) | lokální identitu, zábavu | kreslená mapa, příběhy míst |
| Hráči karetních her online | rychlou partii | volitelná hra proti počítači bez registrace |

Úspěch se měří počtem návštěv pravidel, dočtení až ke kapitole o bodování a stažení PDF a taháku. S volitelnou hrou přibude počet dohraných her a sdílených místností.

## Struktura webu

> *Diagram: mapa stránek – úvod = pravidla, hra a žebříček jsou volitelné. K vidění v online verzi zadání.*

Úvodní stránkou jsou rovnou pravidla, bez vstupní stránky či rozcestníku a jen s úzkým záhlavím s výřezem panoramatu Nuslí. Pokud vznikne hra, vede na ni jen vedlejší, zřetelně popsaný odkaz „Zahrát si“ v záhlaví a na konci pravidel. Tlačítko „Vyzkoušej si“ u zastavení pak otevře herní stůl s připravenou situací.

## Vizuální styl a kreslená grafika Nuslí

Záhlaví je sítotiskový plakát: černá linorytová linka se šrafy, ploché tyrkysové, azurové a červené barvy a červená vrstva s posunutým soutiskem. Zbytek webu zůstává světlý a vzdušný, jen s plakátovými prvky. Kresba pravidla doprovází, nikdy je nepřekrývá. Základem je jedno panorama Nuselského údolí, kde má každé pravidlo své místo a postavu.

### Styl

- **Kresba.** Černá linorytová linka se šrafy, ploché barvy bez přechodů, zrno papíru a červená vrstva tištěná s mírným posunem jako u sítotisku. Teplá, s humorem, ne dětská. Záhlaví v prototypu je vlastní kresba v tomto stylu. Ilustrátor podle ní dodá finální panorama a scény.
- **Barvy.** V záhlaví tyrkysová, azurová, tramvajová červená a černá, doplněné krémovou a žlutou na okna. Zbytek webu stojí na krémovém papíře se zrnem: černé obrysy, tvrdé posunuté stíny v tyrkysové nebo červené a tmavá patička s červenou linkou. Žádné tmavé dřevo ani tmavě zelené sukno, ani na herním stole. Karetní červená a černá zůstávají syté jen na kartách a v textu kvůli kontrastu WCAG AA.
- **První obrazovka patří pravidlům.** Infografika s 9 kapitolami zabere většinu první obrazovky na mobilu 375 px i na desktopu. Plakát v záhlaví je jen pruh vysoký 118–236 px, žádný velký úvodní obrázek.
- **Písmo.** Titulkové plakátové nebo ručně psané a čitelné bezpatkové pro text. Obě s plnou českou diakritikou.
- **Světlý režim je výchozí.** Tmavý režim je nanejvýš volitelný a může přijít později, případně s noční variantou panoramatu s rozsvícenými lampami a okny hospod.

### Dodávky ilustrací

| Dodávka | Obsah | Formát |
| --- | --- | --- |
| Panorama Nuselského údolí | Pohled od Vyšehradu: Nuselský most s metrem uvnitř, Botič, Folimanka, náměstí Bratří Synků s tramvajemi, Divadlo Na Fidlovačce, Nuselské schody, hospoda s hráči | SVG po vrstvách pro parallax a klikací body, WebP 2× |
| Mobilní panorama | Stejná místa přeskládaná na výšku, ne zmenšenina | SVG, WebP 2× |
| Scény pravidel | 9 samostatných scén, jedna na kapitolu pravidel | SVG |
| Postavy | Král Kandahár (maskot), Dáma z Fidlovačky, Žolík; s volitelnou hrou i 3 boti a 6 avatarů hráčů | SVG, pózy pro výhru a prohru |
| Karty | Rub balíčku s motivem Nuslí, 12 dvorních karet (J, Q, K ve 4 barvách), 3 žolíci. Číselné karty klasické, jednotným písmem | SVG |
| Ikony efektů | +3, +2, stůj, otočka, změna barvy, zrcadlo, rychlík, hlášení, trest | SVG |
| Doplňky | Obrázky pro sdílení 1200×630, favicon, ikona aplikace | PNG, SVG |

### Propojení karet s Nuslemi (návrh)

| Karta nebo pravidlo | Nuselský motiv | Proč to sedí |
| --- | --- | --- |
| Král Kandahár (K♦) | Maskot webu, pohádkový král Nuslí | Ryze nuselské hlášení |
| Dvojka – otočení směru | Tramvajová otočka | Tramvaj se otočí a jede zpátky |
| Eso – stůj, nebo přebij esem | Zastávka na náměstí Bratří Synků | Na zastávce se stojí |
| Dáma – změna barvy | Herečka z Divadla Na Fidlovačce | Převlékne kostým, změní barvu |
| Žolík – zrcadlo | Hladina Botiče | Voda zrcadlí, co je nad ní |
| Pětka a sedmička – řada lízání | Nuselské schody | Řada se sčítá schod po schodu |
| Rychlík – tři šestky | Metro C uvnitř Nuselského mostu | Projede naráz |
| Rychlá dvojka | Dvě tramvaje u výhybky | Kdo dřív přehodí výhybku |
| Bodování | Čárky na pivním tácku | Počítá se jako v hospodě |

### Požadavky na ilustrátora

- Kreslí podle vlastních skic a fotek z místa, ne podle cizích fotografií.
- Stavby ve veřejném prostoru lze kreslit. Loga a ochranné známky (divadlo, dopravní podnik) se nepoužijí bez souhlasu.
- Král Kandahár je pohádkový nuselský král. Žádné odkazy na afghánský Kandahár ani vojenské motivy.
- Výhradní a časově neomezená licence pro web, hru, tisk a merch včetně tištěných karet. Předání zdrojových vrstvených souborů.
- AI generování jen pro moodboard. Finální kresby ručně kvůli jednotnému stylu a čistým právům.

## Infografika pravidel

Infografika pravidel je sama úvodní stránka webu, ne samostatná podstránka. Je to procházka Nuslemi: 9 zastavení odpovídá 9 kapitolám oficiálních pravidel. Každé zastavení má scénu, krátký text do 60 slov a animovaný příklad.

**První obrazovka bez kliknutí.** Hned pod úzkým záhlavím je přehled všech 9 kapitol: číslo, nuselské místo a jedna věta pravidla. Na mobilu 375 px jde o kompaktní seznam 9 řádků, na desktopu o pás panoramatu s 9 očíslovanými zastaveními. Před přehledem není žádný banner ani rozcestník a klepnutí na kapitolu jen posune na její podrobné zastavení.

Pod přehledem kapitol, ještě před podrobnými zastaveními, stojí dva rychlé bloky:

- **Nuselské prší za 60 sekund.** Čtyři kroky: rozdej 4 karty, přikládej barvu nebo hodnotu, pozor na zvláštní karty, zbav se všech karet.
- **Co je jinak než v klasickém prší.** Pětka za 3 karty, žolík jako zrcadlo, dvojka otáčí směr, Král Kandahár, rychlík, rychlá dvojka a bodování na konci kola.

| # | Zastavení (kapitola) | Co infografika ukazuje | Interakce |
| --- | --- | --- | --- |
| 1 | Cíl hry a rozdání | 55 karet = 52 + 3 žolíci, 4 karty každému, 4 barvy, kárám se říká kandaháry | animace rozdání |
| 2 | První otočená karta | rozhodovací strom: horní karta proti spodní kartě balíčku, zvlášť dáma a žolík | přepínání scénářů, např. 7♥ nad károu a 7♥ nad srdcem |
| 3 | Běžný tah | barva nebo hodnota; když nemáš, lízneš 1 kartu a tah končí | mini hádanka „co můžeš zahrát?“ |
| 4 | Zvláštní karty | mřížka 6 karet s ikonou účinku; eso: další hráč stojí, nebo eso přebije dalším esem a povinnost stát přechází na hráče za ním; pětka nepřebíjí sedmičku | otočení karty ukáže účinek a příklad |
| 5 | Král Kandahár | vývojový diagram „je vrchní karta kárová?“ a příklad 7♣ → 7♥ → 7♦ → K♦ | tlačítko „Král Kandahár!“ se zvukem |
| 6 | Rychlá dvojka | kruh hráčů A–D se šipkami směru podle příkladu z pravidel | animace přepnutí směru s odpočtem |
| 7 | Rychlík | tři šestky naráz, žolík jako náhrada, volba vrchní karty | výběr vrchní karty tažením |
| 8 | Hlášení a tresty | bubliny „Poslední!“ a „Král Kandahár!“, tabulka chybného rozdání | — |
| 9 | Konec kola a bodování | hodnoty karet jako čárky na pivním tácku, příklad hráčů A, B a C | kalkulačka: vyber karty v ruce, ukáže součet |

Další požadavky:

- Text pravidel je uložený strukturovaně (CMS nebo Markdown), aby šel upravit bez programátora. Každá verze pravidel má datum.
- Ke každé infografice existuje textová verze pro čtečky a tisk.
- Ke stažení: pravidla A4 v PDF a kapesní tahák ve velikosti karty.
- S volitelným herním modulem přibude u každého zastavení tlačítko „Vyzkoušej si“, které spustí tu situaci ve hře.

## Volitelná hra: režimy a herní zážitek

Hra je volitelná varianta navíc, web s pravidly funguje i bez ní. Hra proti počítači a soukromá místnost s přáteli tvoří volitelnou fázi 2 a obě už fungují v [prototypu](https://pavelhonza.github.io/nuselskeprsi/hra.html), veřejné hry s cizími jsou fáze 3. Vstup do hry je jen vedlejší odkaz „Zahrát si“.

Pokud hra vznikne, poběží v prohlížeči bez instalace a registrace. Všechny režimy použijí stejný herní engine, takže pravidla platí všude stejně. Herní stůl je světlý jako zbytek webu.

| Režim | Hráči | Popis | Fáze |
| --- | --- | --- | --- |
| Výuková hra | 1 + 2 boti | řízená první hra s nápovědami, projde situace z infografiky | fáze 2 (volitelná) |
| Proti počítači | 1 + 1 až 5 botů | volba obtížnosti a počtu soupeřů, funguje i offline | fáze 2 (volitelná), hotová v prototypu |
| Soukromá místnost | 2–6 lidí, volná místa doplní boti | hra s přáteli přes odkaz nebo kód | fáze 2 (volitelná), hotová v prototypu |
| Rychlá hra s cizími | 2–6 lidí | veřejné přiřazování do her | fáze 3 (volitelná) |

### Boti (postavy z Nuslí)

- **Nováček z Folimanky.** Hraje náhodný povolený tah. Občas zapomene hlásit a nechytá ostatní.
- **Štamgast.** Šetří zvláštní karty, zbavuje se drahých karet (Q♥ za 50 bodů), damí volí barvu, kterou má nejvíc. Nenahlášenou poslední kartu chytí zhruba v polovině případů.
- **Mistr Kandahár.** Počítá odehrané karty, odhaduje ruce soupeřů, plánuje řady sedmiček a pětek a chytá každé opomenutí.

Boti hrají s lidským zpožděním zhruba 1–2 s. Reakční doba na rychlou dvojku závisí na obtížnosti.

### Soukromá místnost

Místnost už funguje v prototypu. Hostitel dostane čtyřmístný kód a odkaz, hráči zadají jen jméno a volná místa doplní počítač. Za odpojeného hráče hraje počítač, po návratu stejným odkazem hráč dostane své místo zpět a kdo přijde do rozehrané hry, převezme místo počítače.

Do produkční verze z bodů níže zbývá QR kód, výběr postavičky, časový limit na tah, přepínač rychlé dvojky, předpřipravené hlášky a držení místa 60 s.

- Hostitel založí místnost a dostane odkaz, krátký kód a QR kód pro hru u jednoho stolu.
- Hráč zadá jen přezdívku a vybere postavičku.
- Hostitel nastaví počet kol, časový limit na tah (výchozí 30 s, pak automatický líz), ruční nebo automatické hlášení a zapnutí rychlé dvojky.
- Po odpojení se místo drží 60 s, pak tahy převezme bot. Hráč se vrátí stejným odkazem.
- Komunikace jen předpřipravenými hláškami a emoji. Bez volného chatu odpadá moderace.

### Hlášení jako herní mechanika

- Když hráči po vyložení zbude jedna karta, objeví se mu tlačítko „Poslední!“. Ostatní mají tlačítko „Chytit!“, dokud nezahraje další hráč. Chycený hráč si lízne trestnou kartu.
- Stejně funguje „Král Kandahár!“ při vyložení K♦.
- V režimu pro začátečníky hlásí hra automaticky.

### Herní stůl

- Mobil na prvním místě, na výšku i na šířku. Ruka dole, balíčky uprostřed, soupeři kolem světlého stolu v nuselské hospodě. Deska je kreslená a světlá, žádné tmavé dřevo ani zelené sukno.
- Na začátku kola je vidět spodní karta dobíracího balíčku, protože rozhoduje o první kartě.
- Stále viditelné: směr hry, hráč na tahu, aktivní účinek (např. „lízáš 6“, „stůjíš“) a barva ohlášená dámou.
- Povolené karty jsou zvýrazněné. Zkušení hráči si zvýraznění vypnou.
- Rychlík: výběr tří karet a pak volba vrchní karty.
- Konec kola: bodová tabulka po kartách, prohrávající hráč označený „míchá“.
- Zvuky a vibrace jdou vypnout. Animace respektují nastavení omezeného pohybu.

## Specifikace herní logiky

Ve volitelné hře hlídá pravidla jeden sdílený herní engine, který používá hra proti počítači, soukromé místnosti i případný herní server pro veřejné hry. Před začátkem vývoje musí zadavatel rozhodnout 18 nejasností z tabulky níže.

### Architektura enginu

- Samostatná knihovna v TypeScriptu: funkce (stav, tah) vrátí nový stav, nebo tah odmítne s důvodem.
- Míchání se seedem, takže jde každou hru přehrát a dohledat spor.
- Stav hry: ruce hráčů, dobírací balíček včetně spodní karty, odhazovací balíček, směr, hráč na tahu, aktivní účinek (lízání N karet, stání), barva ohlášená dámou, čekající hlášení, okno rychlé dvojky, skóre.
- Tahy: zahrát kartu, zahrát rychlík, líznout, zvolit barvu, zvolit vrchní kartu, ohlásit, chytit.
- Volitelné varianty (rychlá dvojka, ruční hlášení) se zapínají v konfiguraci.

### Pravidla v kostce pro vývojáře

1. Povolený tah je stejná barva nebo hodnota jako vrchní karta. Po dámě platí ohlášená barva.
2. Dáma a dvojka jdou na cokoliv kromě aktivní pětky, sedmičky nebo esa.
3. Žolík převezme hodnotu, barvu i účinek karty, na kterou byl položen. Po sedmičce a žolíkovi se lížou 4 karty, po pětce a žolíkovi 6.
4. Aktivní pětka: přebij pětkou, nebo lízni 3 karty za každou pětku v řadě. Sedmička obdobně za 2 karty. Pětka a sedmička se navzájem nepřebíjejí.
5. Aktivní eso: další hráč stojí, nebo eso přebije dalším esem. Povinnost stát pak přechází na hráče za ním.
6. Dvojka obrací směr a jde přebít další dvojkou. Ve dvou hráčích působí jako eso.
7. K♦ jde jen na károvou kartu a hráč musí ohlásit „Král Kandahár!“. Na aktivní károvou kartu ruší její účinek, u řady pětek či sedmiček rozhoduje poslední karta.
8. Rychlík: tři šestky naráz, nejvýš dvě nahrazené žolíkem, barva na barvu, hráč zvolí vrchní kartu.
9. Kdo nemůže hrát, lízne 1 kartu a tah končí, i kdyby ji mohl zahrát.
10. Kolo končí poslední vyloženou kartou. Ostatní sečtou body a hráč s nejvyšším součtem míchá.

### Nejasnosti k rozhodnutí

Řádky 1 a 2 jsou rozpory mezi původními poznámkami a oficiálními pravidly. Ostatní jsou situace, které pravidla neřeší, ale engine je řešit musí.

| # | Situace | Co je nejasné | Návrh | Rozhodnutí |
| --- | --- | --- | --- | --- |
| 1 | Kdo prohrává kolo | Poznámky: „nejméně bodů prohrál“. Pravidla: nejvyšší součet prohrává | Nejvyšší součet prohrává | Ke schválení |
| 2 | „Červená dáma“ za 50 bodů | Poznámky neříkají, jestli jen Q♥, nebo i Q♦ | Jen Q♥ za 50, Q♦ za 20 (jako v příkladu z pravidel) | Ke schválení |
| 3 | Shoda nejvyššího součtu | Kdo míchá | Míchá ten, kdo je po směru hry blíž vítězi | Ke schválení |
| 4 | Kdo začíná | Pravidla neuvádějí | První kolo náhodně, dál hráč po směru za míchajícím | Ke schválení |
| 5 | Délka partie | Pravidla popisují jen jedno kolo | Partie na 5 kol (nastavitelné), pořadí podle počtu prohraných kol, při shodě podle bodů | Ke schválení |
| 6 | Došel dobírací balíček | Odkud lízat | Zamíchat odhazovací balíček kromě vrchní karty. Když nestačí ani ten, lízne se, kolik jde | Ke schválení |
| 7 | Žolík na dámě | Zrcadlí tištěnou, nebo ohlášenou barvu | Žolík je další dáma, hráč ohlásí novou barvu | Ke schválení |
| 8 | Žolík na dvojce | Smí být i rychlou dvojkou | Ano, žolík se chová jako další dvojka | Ke schválení |
| 9 | Žolík na neaktivní kartě | Vzniká nový účinek, např. na už odlízané sedmičce | Ano, chová se jako nově zahraná karta té hodnoty | Ke schválení |
| 10 | K♦ na károvou dvojku | Co znamená zrušit otočení | Směr se vrátí, hraje další hráč za tím, kdo vyložil K♦ | Ke schválení |
| 11 | K♦ na žolíka zrcadlícího káru | Je žolík károvou kartou | Ano, K♦ smí a ruší účinek | Ke schválení |
| 12 | K♦ po dámě, která ohlásila káry | Je to kárová karta | Ano, platná barva je kára | Ke schválení |
| 13 | K♦ na krále jiné barvy | Platí u K♦ shoda hodnoty | Ne, K♦ jde jen na károvou kartu | Ke schválení |
| 14 | Rychlík na aktivní 5, 7 nebo eso | Pravidla neuvádějí | Nesmí | Ke schválení |
| 15 | Žolík navrchu rychlíku | Co zrcadlí | Šestku pod sebou, včetně její barvy | Ke schválení |
| 16 | Kolo skončí zvláštní kartou | Platí její účinek | Ne, kolo končí okamžitě | Ke schválení |
| 17 | Rychlá dvojka online | Jak dlouho čekat | Do tahu hráče na řadě, nejvýš 3 s. Rozhoduje čas přijetí u hostitele místnosti, ve veřejných hrách na serveru | Ke schválení |
| 18 | Tresty za neplatný tah | Online engine neplatný tah nepustí | Tresty jen za hlášení. Chybné rozdání a lichý počet karet online nenastanou, zůstávají jen v textu pravidel | Ke schválení |

Online hra je navržená pro 2–6 hráčů. Pravidla počet hráčů neomezují, 55 karet by stačilo i pro víc.

## Technické a provozní požadavky

Pro MVP stačí obsahový web na CDN. Volitelná hra k němu přidá sdílený engine v TypeScriptu. Soukromé místnosti běží bez vlastního serveru, autoritativní WebSocket server je potřeba až pro veřejné hry ve fázi 3. Dodavatel může navrhnout jiné technologie, pokud je zdůvodní.

### Doporučená architektura

- **Obsahový web:** Astro nebo Next.js, pravidla v Markdownu nebo headless CMS. Obsah se renderuje na serveru kvůli SEO.
- **Ilustrace a animace:** vrstvené SVG, scrollování a parallax např. přes GSAP ScrollTrigger, postavy v Lottie nebo Rive. Bitmapy ve WebP nebo AVIF.
- **Herní klient:** TypeScript, vykreslení v DOM a SVG kvůli přístupnosti. Canvas (např. PixiJS) jen když to bude nutné pro výkon.
- **Soukromé místnosti:** prohlížeče se spojí napřímo přes WebRTC, v prototypu přes knihovnu PeerJS a její veřejný zprostředkovací server. Hru řídí prohlížeč hostitele: míchá, ověřuje tahy enginem a každému hráči posílá jen jeho karty. Hostitel by teoreticky mohl podvádět, mezi přáteli to nevadí.
- **Herní server pro veřejné hry (fáze 3):** Node.js s WebSockety (např. Colyseus nebo Socket.IO). Klient posílá jen záměr tahu, server ho ověří enginem a rozešle nový stav. Ruce soupeřů klient nikdy nedostane.
- **Data:** soukromé místnosti žijí jen v prohlížeči hostitele, veřejné hry ve fázi 3 v paměti serveru nebo v Redisu. Databáze (např. PostgreSQL) až pro účty a žebříček ve fázi 3.
- **Hosting:** web na CDN (Vercel, Netlify nebo Cloudflare), herní server pro fázi 3 na VPS nebo PaaS v EU.

### Požadavky

| Oblast | Požadavek |
| --- | --- |
| Zařízení | mobil od šířky 360 px, tablet, desktop; poslední 2 verze Chrome, Safari (včetně iOS), Firefox, Edge |
| Rychlost webu | Lighthouse Performance na mobilu aspoň 90, LCP pod 2,5 s |
| Plynulost hry | 60 fps na běžném telefonu s Androidem, odezva tahu v ČR pod 200 ms |
| Offline | hra proti počítači jako PWA funguje bez připojení |
| Přístupnost | obsah podle WCAG 2.2 AA; hra ovladatelná klávesnicí, čtečka oznamuje tahy; volitelný čtyřbarevný balíček, aby se barvy daly rozlišit i bez červené a černé |
| Jazyk | čeština; struktura připravená na angličtinu |
| SEO | cílové dotazy „nuselské prší“, „pravidla prší“, „prší online“; sitemap, obrázky pro sdílení u každé stránky |
| Analýza návštěvnosti | bez cookies (Plausible nebo Umami), tedy bez cookie lišty; měří čtení pravidel a stažení PDF, s volitelnou hrou i zahájené a dohrané hry, výukové hry a sdílené místnosti |
| Osobní údaje | bez registrace se ukládá jen přezdívka a anonymní ID v prohlížeči; stránka se zásadami ochrany údajů |
| Bezpečnost a férovost | míchání kryptograficky bezpečným generátorem (v soukromé místnosti v prohlížeči hostitele, ve veřejných hrách na serveru), kontrola každého tahu, omezení počtu požadavků |
| Provoz | sledování chyb (např. Sentry), záznam každé hry pro přehrání sporu, zálohy |
| Bez hazardu | žádné sázky, výhry ani platby ve hře |
| Předání | zdrojové kódy v Git repozitáři zadavatele, dokumentace nasazení, licence k ilustracím a písmům |

## Fáze a rozsah prací

> *Diagram: fáze projektu – šířky pásů nejsou v měřítku času. K vidění v online verzi zadání.*

MVP je samotný web s pravidly. Hra proti počítači a s přáteli (fáze 2) a veřejné hry s cizími (fáze 3) jsou volitelné a začnou jen tehdy, když o ně po spuštění bude zájem. Termíny i rozsah níže jsou hrubý odhad pro porovnání nabídek, ne cenová nabídka. Fáze 2 může vyjít z funkčního prototypu hry i místností.

| Část | Fáze | Orientační rozsah (člověkodny) |
| --- | --- | --- |
| Ilustrace: panorama, 9 scén, maskoti, 15 karet, ikony | 1 – MVP | 20–32 |
| Návrh UX a UI webu | 1 – MVP | 6–9 |
| Web s pravidly a animovanou infografikou na úvodní stránce | 1 – MVP | 15–25 |
| Testování, ladění a spuštění webu | 1 – MVP | 4–6 |
| **Celkem MVP** | **1 – MVP** | **45–72** |
| Herní engine a automatické testy | 2 – volitelná | 10–15 |
| Herní klient: světlý stůl, animace, hlášení, výuková hra | 2 – volitelná | 15–25 |
| Boti ve třech obtížnostech | 2 – volitelná | 8–12 |
| Soukromé místnosti přes odkaz (WebRTC podle prototypu) | 2 – volitelná | 5–8 |
| Ilustrace: boti a avatary hráčů | 2 – volitelná | 5–8 |
| Návrh UI herního stolu | 2 – volitelná | 4–6 |
| Testování a spuštění hry | 2 – volitelná | 2–3 |
| **Celkem hra proti počítači a s přáteli** | **2 – volitelná** | **49–77** |
| Herní server a přiřazování do veřejných her | 3 – volitelná | 12–16 |
| Testování veřejných her | 3 – volitelná | 2–3 |
| **Celkem veřejné hry** | **3 – volitelná** | **14–19** |
| **Celkem všechny fáze** | **1–3** | **108–168** |

## Akceptační kritéria a testovací scénáře

Web s pravidly se spustí, až splní kritéria níže a pravidla otestují hráči, kteří Nuselské prší znají. Scénáře v tabulce jsou kontrolní příklady pro text infografiky. S volitelnou hrou je musí projít i automatické testy enginu.

- [ ] Text a příklady infografiky odpovídají všem 22 scénářům níže. S volitelnou hrou je navíc prochází automatické testy enginu.
- [ ] Text pravidel na webu odpovídá schválené verzi pravidel.
- [ ] Na úvodní stránce je bez jakékoli interakce (klik ani posun) vidět přehled všech 9 kapitol infografiky, na mobilu 375 × 667 px i na desktopu 1366 × 768 px.
- [ ] Světlá paleta splňuje kontrast WCAG 2.2 AA: běžný text aspoň 4,5 : 1, velký text a ikony aspoň 3 : 1, i na akvarelových plochách.
- [ ] Lighthouse na mobilu aspoň 90 a audit přístupnosti bez závažných chyb.
- [ ] Betatest pravidel s aspoň 10 hráči, kteří hru znají z reálu.
- [ ] S volitelnou hrou (fáze 2): hra proti počítači jde dohrát na iOS Safari a Android Chrome.
- [ ] S fází 2: soukromá místnost se 6 hráči odehraje 50 kol bez rozjetí stavu mezi klienty.

| # | Situace | Očekávaný výsledek |
| --- | --- | --- |
| 1 | Začátek: navrchu 7♥, vespod balíčku kára | Sedmička je aktivní: první hráč lízne 2, nebo přebije sedmičkou |
| 2 | Začátek: navrchu 7♥, vespod srdce | Bez účinku, hraje se na srdcovou sedmičku |
| 3 | Začátek: navrchu dáma | Barvu prvního tahu určí spodní karta balíčku |
| 4 | Začátek: navrchu žolík | Převezme hodnotu i barvu spodní karty, její účinek neplatí |
| 5 | Začátek: žolík navrchu i vespod | Horní žolík převezme první kartu odspodu, která není žolík |
| 6 | 7♣, pak žolík | Další hráč lízne 4 karty |
| 7 | Pětka, pak žolík | Další hráč lízne 6 karet |
| 8 | Sedmička na aktivní pětku | Tah odmítnut |
| 9 | 7♣ → 7♥ → 7♦ → K♦ s hlášením | Nikdo nelíže |
| 10 | 7♣ → 7♦ → 7♥ → K♦ | Tah odmítnut, poslední karta není kárová |
| 11 | Eso, pak eso | Povinnost stát přechází na dalšího hráče |
| 12 | Dva hráči, dvojka | Soupeř stojí |
| 13 | Dáma na aktivní eso | Tah odmítnut |
| 14 | Pořadí A → B → C → D, A dá dvojku, B dá dvojku dřív než D | Směr obnoven, hraje C |
| 15 | Totéž, ale D zahraje dřív | B už rychlou dvojku dát nesmí |
| 16 | Na 9♥ rychlík 6♥, 6♣, 6♦, navrchu 6♦ | Další hráč hraje na 6♦ |
| 17 | Rychlík z 6♥ a dvou žolíků / ze tří žolíků | Povolen / odmítnut |
| 18 | Hráč lízne z nouze kartu, kterou by mohl zahrát | Tah končí, karta zůstává v ruce |
| 19 | Nenahlášená poslední karta, soupeř chytí včas | Hráč lízne 1 trestnou kartu |
| 20 | K♦ bez hlášení, soupeř chytí včas | Hráč lízne 1 trestnou kartu |
| 21 | A dohraje, B má osmičku, C má Q♦ a pětku | B 8 bodů, C 25 bodů, C prohrává a míchá |
| 22 | Došel dobírací balíček | Postup podle rozhodnutí č. 6 v tabulce nejasností |

## Otevřené otázky k rozhodnutí

Tyto otázky je potřeba rozhodnout ve fázi 0, protože ovlivňují rozpočet, termín i výběr dodavatele.

- [ ] Rozhodnout 18 nejasností v pravidlech (tabulka v kapitole Specifikace herní logiky).
- [ ] Jestli hra proti počítači a s přáteli (obojí už funguje v prototypu) patří do prvního vydání, nebo až do volitelné fáze 2 podle zájmu o web s pravidly.
- [ ] Jestli web nabídne volitelný tmavý režim, nebo zůstane jen světlý.
- [ ] Kdo web postaví: agentura, freelancer, nebo vlastní vývoj s AI nástroji.
- [ ] Rozpočet a cílový termín spuštění.
- [ ] Kterého ilustrátora oslovit a do kdy chceme stylové skici.
- [ ] Ověřit a zaregistrovat nuselskeprsi.cz, případně i variantu s pomčkou.
- [ ] Kdo je autorem a správcem oficiálních pravidel a kdo schvaluje jejich změny.
- [ ] Příběh vzniku hry: kdo ji vymyslel, kdy a ve které nuselské hospodě. Obsah pro stránku Nusle a hra.
- [ ] Spolupráce s MČ Praha 2 a Praha 4, Divadlem Na Fidlovačce nebo místními hospodami (turnaj, propagace). Užití jejich jmen a log jen se souhlasem.
- [ ] Financování provozu: žádné, dobrovolný příspěvek, nebo prodej tištěných karet.
- [ ] Angličtina už v MVP, nebo až později podle zájmu.
