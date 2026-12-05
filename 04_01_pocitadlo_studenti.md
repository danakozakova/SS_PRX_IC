# PRX · Téma 04 — Počítadlo (+ / −)

**Cieľ:** postaviť appku s počítadlom, ktoré vie **pripočítať aj odpočítať**. Nadväzuje na etudy z `04_udalosti_studenti.md` (bind, `self.`, stav appky) — teraz máme **dve tlačidlá** a appka musí vedieť, **ktoré** z nich ju zavolalo.

Pracujeme v `app.py`. Keď niečo nefunguje, prvé je **prečítať chybu v termináli**.

> **Kostra = čo má appka robiť, nie hotový kód.** Hlavičky (`Trieda`, `build()`, `funkcia …`) ukazujú, čo tam má byť; v tele je **slovom popísané**, čo má daná časť robiť. Zápis v Pythone je na tebe.

---

## Náčrt vzhľadu

Najprv si nakreslíme, čo kde je: vľavo nápis s počtom, vpravo dve tlačidlá pod sebou.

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
   vľavo nápis             vpravo dve
                           tlačidlá pod sebou
```

Vonkajší `BoxLayout` je **vodorovný** (nápis vedľa tlačidiel). Vpravo je **zvislý** `BoxLayout` s dvoma tlačidlami pod sebou.

---

## Etuda 1 — Vzhľad (nič ešte nereaguje)

Postav len **vzhľad** podľa náčrtu. Tlačidlá zatiaľ nič nerobia.

```
Trieda PocitadloApp:
    build():
        Vodorovný BoxLayout, do ktorého pridáš:
          1. nápis „Počet: 0"
          2. zvislý BoxLayout s tlačidlami „+" a „−"
```

**Otázka:** klikni na „+". Čo sa stane? (Zatiaľ nič — to hneď zmeníme.)

---

## Etuda 2 — Metóda `zmen` (zatiaľ ju nikto nevolá)

Pridaj appke vlastnú funkciu `zmen`. Zatiaľ nech len **vypíše do terminálu**, že ju niekto zavolal.

```
Trieda PocitadloApp:
    build():
        ... (vzhľad ako v etude 1)

    funkcia zmen(self, kto_zavolal):
        vypíše do terminálu „Niekto ma zavolal!"
```

- `kto_zavolal` je **to tlačidlo, ktoré funkciu spustilo** — zatiaľ ho nepotrebujeme, ale napísané tam byť musí.
- Funkcia sa **ešte nespustí** — v `build` sme ju na žiadne tlačidlo nenaviazali.

---

## Etuda 3 — Bind na „+" (v okne sa stále nič nemení)

Nabinduj tlačidlo „+" na funkciu `zmen` (píšeme **meno** funkcie, bez zátvoriek). Klikni.

V **termináli** sa niečo vypíše — ale **nápis v okne sa stále nemení**. Prečo? Lebo vo funkcii `zmen` zatiaľ **nenastavujeme text nápisu**.

**Otázka:** kde sa prejaví klik teraz — v okne, alebo v termináli?

---

## Etuda 4 — Doplň nastavenie nápisu (teraz to funguje)

Nápis aj číslo si **odlož do appky**, aby ich videli obe funkcie: `self.pocet_label` (nápis) a `self.pocet` (číslo, na začiatku 0). Vo funkcii `zmen` **zvýš počet o 1** a prepíš text nápisu.

```
Trieda PocitadloApp:
    build():
        Zapamätaj si počet (0). Vytvor nápis „Počet: 0" (odlož do appky) a tlačidlá „+"/„−"; „+" naviaž na zmen

    funkcia zmen(self, kto_zavolal):
        zvýši počet o 1 a prepíše nápis na aktuálny počet
```

**Otázka:** prečo musí byť nápis odložený v `self.`? (Nápoveda: vyrobíme ho v `build`, ale meníme v `zmen`.)

---

## Etuda 5 — Druhé tlačidlo „−" (problém!)

Nabinduj aj „−" na **tú istú** funkciu `zmen`. Vyskúšaj.

Problém: pri **oboch** tlačidlách sa počet **zvyšuje**. Appka ešte nevie rozlíšiť, ktoré tlačidlo ju zavolalo.

---

## Etuda 6 — Ktoré tlačidlo ma zavolalo? (objekt, nie text)

Funkcia dostane `kto_zavolal` — to je **objekt tlačidla**, ktoré ju spustilo. Tlačidlá si odlož do appky (`self.tlacidlo_plus`, `self.tlacidlo_minus`) a **porovnaj**:

```
    funkcia zmen(self, kto_zavolal):
        ak kto_zavolal je tlačidlo plus  → pripočítaj 1
        inak                              → odpočítaj 1
        prepíš nápis na aktuálny počet
```

> **Správne je porovnávať objekt**, nie text: `kto_zavolal == self.tlacidlo_plus`, nie `kto_zavolal.text == "+"`. Text sa môže kedykoľvek zmeniť, objekt je istý — preto je to technicky krajšie.

---

## Etuda 7 — Nepusti počítadlo pod 0

Pridaj poistku: **odpočítaj len vtedy, keď je počet väčší ako 0**. Inak nechaj 0.

**Otázka:** čo sa stane bez tejto poistky, keď klikneš „−" na nule?

---

### Na koniec — odpovedz si

- Čo je `kto_zavolal` a načo nám je, keď má jedna funkcia obsluhovať dve tlačidlá?
- Prečo porovnávame objekt, a nie text tlačidla?
- Kde si odkladáme počet a nápis — a prečo?
