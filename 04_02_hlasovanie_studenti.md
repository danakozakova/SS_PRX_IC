# PRX · Téma 04 — Hlasovanie (vzhľad)

**Cieľ:** postaviť appku na jednoduché hlasovanie **Áno / Nie**. **Dnes len vzhľad** — rozloženie prvkov. Reakcie (počítanie hlasov) pridáme nabudúce.

Appka sa skladá z **vnorených `BoxLayout`-ov**. Najprv si nakreslíme, čo kde je.

---

## Náčrt vzhľadu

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

Vonkajší `BoxLayout` je **zvislý** (`orientation="vertical"`) — prvky idú pod sebou. Vnútri sú **dva vodorovné** `BoxLayout`-y: jeden s tlačidlami vedľa seba, druhý s dvoma stavovými nápismi vedľa seba.

---

## Etuda 1 — Postav vzhľad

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
- Nápisy, ktoré budeme neskôr meniť („Áno: 0", „Nie: 0"), si rovno **odlož do appky** (`self.`) — nabudúce sa nám zídu.

**Otázka:** ktoré prvky sú `Label` a ktoré `Button`? Koľko `BoxLayout`-ov má appka celkovo?

---

## Čo bude nabudúce (zatiaľ nerobíme)

- „Áno" pripočíta hlas k Áno, „Nie" k Nie — **jedna funkcia**, rozlíšime cez `kto_zavolal` (objekt, nie text).
- „Vynuluj" vráti oba počty na 0.
- Po každom kliku **prepísať** stavové nápisy.
