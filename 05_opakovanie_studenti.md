# PRX · Téma 05 — Opakovanie: počítadlo a hlasovanie (udalosti a stav)

**Cieľ:** poriadne si **upevniť** tému 04 — appka, ktorá **reaguje** (`bind` + funkcia) a **pamätá si stav** (`self.`). Žiadna nová téma — len nové príklady na prebrané učivo (+ jednoduché `if`). Appku dnes postavíme **po krokoch (etudy)**: na každom kroku pridáme kúsok a pozrieme, čo (ne)funguje a **prečo**.

Pracujeme v `app.py`. Keď niečo nefunguje, prvé je **prečítať chybu v termináli**.

> Spustenie: v termináli VS Code (s aktívnym `.venv`) napíš `python app.py`.
> **Kostra = čo má appka robiť, nie hotový kód.** Hlavičky ukazujú, čo tam má byť; telo je popísané slovom. Zápis v Pythone je na tebe.

---

## Časť A — Rýchle opakovanie (odpovedz spamäti)

1. Čo robí `tlacidlo.bind(on_press=self.zmen)`? A prečo píšeme `self.zmen` **bez zátvoriek**?
2. Prečo nápis/políčko **odkladáme do appky** cez `self.`? Čo by sa stalo bez `self.`?
3. Čo je „**stav appky**"? Uveď príklad.
4. V hlavičke `def zmen(self, kto_zavolal):` — čo je `kto_zavolal`? (Dnes ho **využijeme** — a to **správne**.)

---

## Časť B — Počítadlo (`+` / `−`) po krokoch

### Náčrt vzhľadu

Vľavo nápis s počtom, vpravo dve tlačidlá pod sebou.

```
BoxLayout (horizontal)
┌───────────────────────┬────────────┐
│                       │ BoxLayout  │
│   Label               │ (vertical) │
│   "Počet: 0"          │  ┌───────┐ │
│                       │  │   +   │ │
│                       │  ├───────┤ │
│                       │  │   −   │ │
│                       │  └───────┘ │
└───────────────────────┴────────────┘
```

Vonkajší `BoxLayout` je **vodorovný** (nápis vedľa tlačidiel), vpravo je **zvislý** `BoxLayout` s dvoma tlačidlami pod sebou.

### Etuda 1 — Vzhľad (nič ešte nereaguje)

```
Trieda PocitadloApp:
    build():
        Vodorovný BoxLayout:
          - nápis „Počet: 0"
          - zvislý BoxLayout s tlačidlami „+" a „−"
```

**Otázka:** klikni na „+". Čo sa stane? (Zatiaľ nič — to hneď zmeníme.)

### Etuda 2 — Metóda `zmen` (zatiaľ ju nikto nevolá)

Pridaj appke funkciu `zmen`. Zatiaľ nech len **vypíše do terminálu**, že ju niekto zavolal.

```
    funkcia zmen(self, kto_zavolal):
        vypíše do terminálu „Niekto ma zavolal!"
```

- `kto_zavolal` je **to tlačidlo, ktoré funkciu spustilo** — zatiaľ ho nepotrebujeme, ale napísané tam byť musí.
- Funkcia sa **ešte nespustí** — v `build` nie je naviazaná na žiadne tlačidlo.

### Etuda 3 — Bind na „+" (nápis sa stále nemení)

Nabinduj „+" na funkciu `zmen` (meno funkcie, **bez zátvoriek**). Klikni. V **termináli** sa niečo vypíše, ale **nápis v okne sa nemení** — prečo? Lebo vo funkcii `zmen` zatiaľ **nenastavujeme text nápisu**.

### Etuda 4 — Doplň nastavenie nápisu (teraz to funguje)

Nápis aj číslo si **odlož do appky**: `self.pocet_label` (nápis) a `self.pocet` (číslo, na začiatku 0).

```
    build():
        Zapamätaj si počet (0). Vytvor nápis „Počet: 0" (odlož do appky) a tlačidlá; „+" naviaž na zmen

    funkcia zmen(self, kto_zavolal):
        zvýši počet o 1 a prepíše nápis na aktuálny počet
```

**Otázka:** prečo musí byť nápis v `self.`? (Vyrobíme ho v `build`, ale meníme v `zmen`.)

### Etuda 5 — Druhé tlačidlo „−" (problém!)

Nabinduj aj „−" na **tú istú** funkciu `zmen`. Vyskúšaj: pri **oboch** tlačidlách sa počet **zvyšuje**. Appka nevie, ktoré tlačidlo ju zavolalo.

### Etuda 6 — Ktoré tlačidlo ma zavolalo? (objekt, nie text)

Tlačidlá si odlož do appky (`self.tlacidlo_plus`, `self.tlacidlo_minus`) a vo funkcii **porovnaj objekt**, ktorý ju zavolal:

```
    funkcia zmen(self, kto_zavolal):
        ak kto_zavolal je tlačidlo plus  → pripočítaj 1
        inak                              → odpočítaj 1
        prepíš nápis na aktuálny počet
```

> **Správne je porovnávať objekt**, nie text: `kto_zavolal == self.tlacidlo_plus`, **nie** `kto_zavolal.text == "+"`. Text tlačidla sa môže kedykoľvek zmeniť, objekt je istý — preto je to technicky krajšie a spoľahlivejšie.

### Etuda 7 — Nepusti počítadlo pod 0

Pridaj poistku: **odpočítaj len vtedy, keď je počet väčší ako 0** (jednoduché `if`). Inak nechaj 0.

**Otázka:** čo sa stane bez tejto poistky, keď klikneš „−" na nule?

---

## Časť C — Hlasovanie (`Áno` / `Nie` / `Vynuluj`) — vzhľad

To isté ako počítadlo, len **dva počty naraz**. **Dnes postavíme len vzhľad**; reakcie (počítanie hlasov) dorobíme nabudúce.

### Náčrt vzhľadu

```
BoxLayout (vertical)
┌─────────────────────────────────────────────┐
│ Label:  "Hlasovanie za:"                     │
├─────────────────────────────────────────────┤
│ BoxLayout (horizontal)                       │
│  ┌────────┐ ┌────────┐ ┌─────────────────┐   │
│  │  Áno   │ │  Nie   │ │     Vynuluj     │   │
│  └────────┘ └────────┘ └─────────────────┘   │
├─────────────────────────────────────────────┤
│ Label:  "Stav:"                              │
├─────────────────────────────────────────────┤
│ BoxLayout (horizontal)                       │
│   Label "Áno: 0"        Label "Nie: 0"       │
└─────────────────────────────────────────────┘
```

Vonkajší `BoxLayout` je **zvislý** (`orientation="vertical"`). Vnútri sú **dva vodorovné** `BoxLayout`-y: jeden s tromi tlačidlami, druhý s dvoma stavovými nápismi.

### Etuda 1 — Postav vzhľad

```
Trieda HlasovanieApp:
    build():
        Zvislý BoxLayout, do ktorého pridáš:
          1. nápis „Hlasovanie za:"
          2. vodorovný BoxLayout s tlačidlami „Áno", „Nie", „Vynuluj"
          3. nápis „Stav:"
          4. vodorovný BoxLayout s dvoma nápismi „Áno: 0" a „Nie: 0"
        (zatiaľ nič nereaguje — len vzhľad)
```

- Všímaj si **orientáciu** každého `BoxLayout`-u.
- Nápisy „Áno: 0" a „Nie: 0" si rovno **odlož do appky** (`self.`) — nabudúce ich budeme meniť.

**Otázka:** ktoré prvky sú `Label` a ktoré `Button`? Koľko `BoxLayout`-ov má appka celkovo?

### Čo bude nabudúce (reakcie)

- „Áno" pripočíta k Áno, „Nie" k Nie — **jedna funkcia**, rozlíšenie cez `kto_zavolal` (**objekt**, nie text).
- „Vynuluj" vráti oba počty na 0.
- Po každom kliku **prepísať** stavové nápisy (napr. `Áno: 3`, `Nie: 1`).

---

## Časť D — Rozšírenia (ak zvýši čas)

1. **Krok po 10.** Uprav počítadlo tak, aby „+" pripočítalo rovno 10.
2. **Chlapci / Dievčatá.** Sprav z hlasovania počítadlo „Chlapci" a „Dievčatá", každé so **svojím** počtom (`self.chlapci`, `self.dievcata`) — ale stále **jedna** funkcia, rozlíšená cez `kto_zavolal`.

---

### Na koniec hodiny — over si

- Ako jedna funkcia obslúži **viac** tlačidiel? Podľa čoho zistí, ktoré ju zavolalo — a prečo porovnávame **objekt**, nie text?
- Prečo musí byť počet v `self.` a nie lokálne vo funkcii?
- Kde v okne je **vnorený** layout a načo tam je?
