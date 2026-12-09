# Prototyp webu nuselskeprsi.cz

Klikací prototyp webu. Na první obrazovce jsou hned pravidla, hra je jen doplňková varianta.

| Soubor | Stránka |
| --- | --- |
| [index.html](index.html) | **Úvodní stránka = pravidla.** Všech 9 kapitol oficiálních pravidel jako trasa po Nuslích (každá kapitola je jedna „zastávka“), s tabulkou bodů a příklady. Pravidla začínají hned pod záhlavím, na telefonu i na počítači. |
| [zahlavi.svg](zahlavi.svg) | Záhlaví obou stránek jako sítotiskový plakát: Vyšehrad, Nuselský most, Pankrác, červená tramvaj a karty, které prší z nebe. Generuje ho skript [tools/zahlavi.py](../tools/zahlavi.py) (`python tools/zahlavi.py web/zahlavi.svg`). |
| [hra.html](hra.html) | **Varianta: hra proti počítači nebo online s kamarády.** Vede na ni odkaz „Zahrát si“ v menu a na konci pravidel. |

Záhlaví je ve stylu sítotiskového plakátu: tyrkysová, tramvajová červená a černá tuš, linorytové šrafování a lehce posunutý červený tisk. Zbytek stránek zůstává světlý (papírové pozadí s jemným zrnem) a plakátový styl jen připomíná: černé obrysy rámečků, tvrdé posunuté stíny a tmavá patička. Světlé zůstávají i při tmavém režimu systému.

**Veřejná verze:** https://pavelhonza.github.io/nuselskeprsi/ – GitHub Pages ji servíruje z větve `gh-pages`, která obsahuje jen složku `web/`. Po změně ve `web/` a commitu do `main` web aktualizujete z kořene repozitáře příkazem:

```powershell
git subtree push --prefix web origin gh-pages
```

Soukromá kopie v Claude: https://claude.ai/artifact/YajoVtPboFmqWRCkBjqQhr

## Spuštění

Stačí otevřít [index.html](index.html) v prohlížeči. Písma se načítají z Google Fonts, bez internetu se použije záložní písmo.

Přes lokální server z kořene repozitáře:

```powershell
python -m http.server 8766 -d web
```

Pak otevřete http://localhost:8766.

## Varianta: hra proti počítači a online

Hra pravidla nijak nemění. Kdyby se od nich někde lišila, platí text pravidel.

### Co hra umí

- Hra s 1–5 počítačovými soupeři ve třech obtížnostech: Nováček z Folimanky, Štamgast a Mistr Kandahár.
- Všechna pravidla z kapitol 1–9:
  - pětky (dobírá se 3) a sedmičky (dobírá se 2) se sčítají
  - eso: další stojí, nebo přebije esem
  - dvojka otáčí směr, rychlá dvojka jde i mimo tah
  - dáma mění barvu
  - žolík zrcadlí kartu pod sebou
  - král Kandahár ruší účinek kárové karty
  - rychlík ze tří šestek
  - hlášení „Poslední!“ a „Král Kandahár!“ s chytáním
  - bodování a tácek s čárkami
- Partie na 1, 3, 5 nebo 10 kol, nápověda hratelných karet a automatické dobírání.
- Kreslené záhlaví s Nuslemi (Vyšehrad, Nuselský most, tramvaj) a tahák pravidel.

### Online místnost

Nad herním stolem je panel **Hrát online s kamarády**:

1. Jeden hráč klikne na **Založit místnost** a napíše své jméno. Dostane čtyřmístný kód (např. `K7QX`) a odkaz `hra.html?mistnost=K7QX`, který pošle ostatním.
2. Ostatní otevřou odkaz, nebo kliknou na **Připojit se kódem**. Napíšou jméno a přisednou ke stolu.
3. Zakladatel zvolí počet hráčů u stolu (2–6), obtížnost počítače a délku partie a klikne na **Začít hru**. Volná místa doplní počítač.

Jak to funguje:

- Prohlížeče se spojují napřímo přes WebRTC. Knihovna [PeerJS](https://peerjs.com) 1.5.4 se načte z CDN (unpkg, záložně jsDelivr) až při založení nebo připojení, s kontrolou integrity (SRI). Spojení zprostředkuje veřejný server PeerJS, za přísnějšími sítěmi pomůže jeho TURN server. Vlastní server ani databáze nejsou potřeba.
- Hru řídí prohlížeč zakladatele: míchá, hlídá pravidla a hraje za počítačové soupeře. Každému hráči posílá jen jeho karty, u ostatních jen jejich počet. Zakladatel proto musí mít stránku otevřenou, jeho odchodem místnost končí.
- Kdo vypadne nebo obnoví stránku, za toho dál hraje počítač. Po novém připojení ze stejné záložky se hráč vrátí na své místo. Kdo se připojí do rozehrané hry, převezme místo počítačového soupeře.
- Hlášení „Poslední!“ a „Král Kandahár!“: lidského hráče může jiný člověk chytit nejdřív 2 sekundy po zahrání karty.
- Záznam hry se online píše ve třetí osobě, aby dával smysl všem u stolu.

Online hra funguje jen přes http(s), tedy na veřejné adrese nebo přes lokální server. V soukromé kopii v Claude online hra nemusí fungovat, sandbox může blokovat spojení.

Kontrola: v konzoli prohlížeče spusťte `npTest(150)`. Příkaz odsimuluje 150 partií mezi počítačovými hráči a ověří, že ve hře je pořád všech 55 karet.

### Volby tam, kde pravidla nejsou jednoznačná

[Zadání webu](../docs/zadani.md) uvádí 18 nejasností k rozhodnutí. Hra do té doby používá tyto volby:

- Kolo prohrává hráč s nejvyšším součtem bodů. Při shodě prohrává ten, kdo je ve směru hry blíž vítězi.
- Partie má 5 kol. Pořadí určuje nejméně proher, potom nejméně bodů.
- Žolík zahraný na dámu platí jako dáma a hráč volí novou barvu.
- Žolík jde použít jako rychlá dvojka.
- Král Kandahár na aktivní károvou dvojku vrací směr hry.
- Kolo končí hned po vyložení poslední karty.

Až padne rozhodnutí, upravte hru podle tabulky v kapitole *Specifikace herní logiky* v zadání.
