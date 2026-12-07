# Prototyp webu nuselskeprsi.cz

Klikací prototyp webu. Na první obrazovce jsou hned pravidla, hra je jen doplňková varianta.

| Soubor | Stránka |
| --- | --- |
| [index.html](index.html) | **Úvodní stránka = pravidla.** Všech 9 kapitol oficiálních pravidel jako trasa po Nuslích (každá kapitola je jedna „zastávka“), s tabulkou bodů a příklady. Pravidla začínají hned pod kresleným panoramatem, na telefonu i na počítači. |
| [hra.html](hra.html) | **Varianta: hra proti počítači.** Vede na ni odkaz „Zahrát si“ v menu a na konci pravidel. |

Obě stránky mají světlý vzhled: papírové pozadí, kresba tuší s jemnými akvarelovými výplněmi, tramvajová červená jen jako akcent. Světlé zůstávají i při tmavém režimu systému.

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

## Varianta: hra proti počítači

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
