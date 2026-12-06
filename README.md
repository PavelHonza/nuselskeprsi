# Nuselské prší – nuselskeprsi.cz

Web o karetní hře **Nuselské prší**. Pravidla jsou podaná jako kreslená infografika, která je propojená s pražskými Nuslemi. Hru si jde zahrát proti počítači nebo s přáteli.

Repozitář obsahuje zadání webu, oficiální pravidla a klikací prototyp hry proti počítači.

## Obsah

| Cesta | Co to je |
| --- | --- |
| [docs/zadani.md](docs/zadani.md) | Zadání webu: cíle, struktura, vizuální styl, infografika, herní logika, fáze a akceptační kritéria |
| [docs/pravidla-nuselske-prsi.docx](docs/pravidla-nuselske-prsi.docx) | Původní poznámky a oficiální pravidla hry (9 kapitol) |
| [prototyp/index.html](prototyp/index.html) | Prototyp hry proti počítači, jeden soubor HTML bez závislostí |

Online verze (jsou soukromé, dokud je nenasdílíte):

- Zadání s diagramy a rozhodovací tabulkou: https://claude.ai/artifact/Vq7mMGM1JzcBUWYQ7rWcgd
- Hratelný prototyp: https://claude.ai/artifact/YajoVtPboFmqWRCkBjqQhr

V `docs/zadani.md` jsou místo dvou diagramů (mapa stránek, fáze projektu) jen textové odkazy. Diagramy jsou k vidění v online verzi.

## Spuštění prototypu

Stačí otevřít `prototyp/index.html` v prohlížeči. Písma se načítají z Google Fonts, bez internetu se použije záložní písmo.

Prototyp jde spustit i přes lokální server:

```powershell
python -m http.server 8765 -d prototyp
```

Pak otevřete http://localhost:8765.

## Co prototyp umí

- Hra s 1–5 počítačovými soupeři ve třech obtížnostech: Nováček z Folimanky, Štamgast a Mistr Kandahár.
- Kompletní pravidla z dokumentu:
  - pětky (líže 3) a sedmičky (líže 2) se sčítají
  - eso – další stojí
  - dvojka otáčí směr, rychlá dvojka jde i mimo tah
  - dáma mění barvu
  - žolík zrcadlí kartu pod sebou
  - kárový král ruší účinek kárové karty
  - rychlík 666
  - hlášení „Poslední!“ a „Král Kandahár!“ s chytáním
  - bodování a tácek s čárkami
- Partie na 1, 3, 5 nebo 10 kol, nápovědy hratelných karet a automatické lízání.
- Kreslené záhlaví s Nuslemi (Vyšehrad, Nuselský most, tramvaj) a ťahák pravidel.

Kontrola enginu: v konzoli prohlížeče spusťte `npTest(150)`. Odsimuluje 150 partií mezi boty a ověří, že ve hře je pořád všech 55 karet.

### Výchozí volby u nejasností v pravidlech

Zadání uvádí 18 nejasností k rozhodnutí. Prototyp do té doby používá tyto výchozí volby:

- Kolo prohrává hráč s nejvyšším součtem bodů. Při shodě prohrává ten, kdo je ve směru hry blíž vítězi.
- Partie má 5 kol. Pořadí určuje nejméně proher, potom nejméně bodů.
- Žolík zahraný na dámu platí jako dáma a hráč volí novou barvu.
- Žolík jde použít jako rychlá dvojka.
- Kárový král na živou károvou dvojku vrací směr hry.
- Kolo končí hned po odhození poslední karty.

Až padne rozhodnutí, upravte engine podle tabulky v kapitole *Specifikace herní logiky*.

## Další kroky

1. Rozhodnout nejasnosti v pravidlech a otevřené otázky (poslední kapitola zadání).
2. Ověřit a zaregistrovat doménu nuselskeprsi.cz.
3. Oslovit ilustrátora kvůli kresleným Nuslím a vlastním kartám.
4. Postavit web podle fází v zadání: MVP s infografikou a hrou proti počítači, potom multiplayer.
