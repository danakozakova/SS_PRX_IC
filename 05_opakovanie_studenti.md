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

## Časť C — Hlasovanie (`Áno` / `Nie` / `Vynuluj`)

To isté ako počítadlo, len **dva počty naraz**. Vzhľad už máme z minulej hodiny — **dnes dorobíme reakcie** (počítanie hlasov).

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

### Etuda 2 — Zapamätaj si počty (`self.ano`, `self.nie`)

Vzhľad už máš. Teraz si v `build` **odlož do appky** dva počty: `self.ano` a `self.nie`, oba na začiatku 0. (Nápisy „Áno: 0" a „Nie: 0" už v appke máš z Etudy 1.)

```
    build():
        Zapamätaj si počet Áno (0) a počet Nie (0).
        (zvyšok vzhľadu ostáva ako v Etude 1)
```

### Etuda 3 — Funkcia `hlasuj` (zatiaľ ju nikto nevolá)

Pridaj appke funkciu `hlasuj`. Zatiaľ nech len **vypíše do terminálu**, že niekto hlasoval.

```
    funkcia hlasuj(self, kto_zavolal):
        vypíše do terminálu „Niekto hlasoval!"
```

- `kto_zavolal` je **to tlačidlo, ktoré funkciu spustilo** — o chvíľu ho využijeme.
- Funkcia sa **ešte nespustí** — v `build` nie je naviazaná na žiadne tlačidlo.

### Etuda 4 — Nabinduj „Áno" aj „Nie" (nápisy sa stále nemenia)

Nabinduj **obe** tlačidlá na **tú istú** funkciu `hlasuj` (meno funkcie, **bez zátvoriek**). Klikni: v **termináli** sa niečo vypíše, ale **nápisy v okne sa nemenia** — prečo? Lebo `hlasuj` zatiaľ **nepočíta ani neprepisuje nápisy**. Navyše appka ešte **nevie**, ktoré tlačidlo ju zavolalo — reaguje na obe rovnako.

### Etuda 5 — Ktoré tlačidlo hlasovalo? (objekt, nie text) + počítaj

Tlačidlá si **odlož do appky** (`self.tlacidlo_ano`, `self.tlacidlo_nie`) a vo funkcii **porovnaj objekt**, ktorý ju zavolal. Podľa toho pripočítaj k správnemu počtu a **prepíš** oba nápisy.

```
    funkcia hlasuj(self, kto_zavolal):
        ak kto_zavolal je tlačidlo Áno  → pripočítaj 1 k počtu Áno
        inak                             → pripočítaj 1 k počtu Nie
        prepíš nápis Áno na aktuálny počet Áno
        prepíš nápis Nie na aktuálny počet Nie
```

> **Správne je porovnávať objekt**, nie text: `kto_zavolal == self.tlacidlo_ano`, **nie** `kto_zavolal.text == "Áno"`. Text tlačidla sa môže zmeniť, objekt je istý.

### Etuda 6 — Tlačidlo „Vynuluj"

„Vynuluj" má vrátiť **oba** počty na 0 a prepísať nápisy. To je iná úloha ako hlasovanie — daj jej **vlastnú funkciu** `vynuluj` a nabinduj naň tretie tlačidlo.

```
    funkcia vynuluj(self, kto_zavolal):
        vynuluj počet Áno aj počet Nie
        prepíš oba nápisy na „… : 0"
```

**Otázka:** prečo má „Vynuluj" vlastnú funkciu a nerobíme ho tiež cez `hlasuj`?

---

## Časť D — Rozšírenia (ak zvýši čas)

1. **Krok po 10.** Uprav počítadlo tak, aby „+" pripočítalo rovno 10.
2. **Chlapci / Dievčatá.** Sprav z hlasovania počítadlo „Chlapci" a „Dievčatá", každé so **svojím** počtom (`self.chlapci`, `self.dievcata`) — ale stále **jedna** funkcia, rozlíšená cez `kto_zavolal`.

---

## Časť E — Anketa s viacerými možnosťami (`for` cyklus) ⭐

Hlasovanie malo dve tlačidlá. Čo ak chceme hlasovať za **viac možností** (napr. obľúbené jedlo)? Tlačidlá **nevypisujeme ručne** — vyrobíme ich **`for` cyklom** zo zoznamu možností. Tá istá myšlienka ako dnes (jedna funkcia obslúži viac tlačidiel), len teraz tlačidiel môže byť koľkokoľvek.

### Náčrt vzhľadu

```
BoxLayout (vertical)
┌────────────────────────────────────────────┐
│ Label:  "Hlasuj za jedlo:"                   │
├────────────────────────────────────────────┤
│ BoxLayout (horizontal)                       │
│  ┌───────┐ ┌───────────┐ ┌───────┐           │
│  │ Pizza │ │ Cestoviny │ │ Šalát │  ← for    │
│  └───────┘ └───────────┘ └───────┘           │
├────────────────────────────────────────────┤
│ Label:  "Pizza: 0   Cestoviny: 0   Šalát: 0" │
└────────────────────────────────────────────┘
```

### Etuda 1 — Zoznam možností a počty

Do appky si odlož **zoznam možností**, rovnako dlhý **zoznam počtov** (samé nuly) a prázdny zoznam na tlačidlá:

```
    build():
        self.moznosti = zoznam ["Pizza", "Cestoviny", "Šalát"]
        self.pocty     = zoznam núl, rovnako dlhý ako moznosti
        self.tlacidla  = prázdny zoznam (sem budeme ukladať tlačidlá)
```

### Etuda 2 — `for` cyklus: vyrob tlačidlá

Namiesto troch riadkov „vyrob tlačidlo, nabinduj, pridaj" napíšeš **jeden** `for` cyklus:

```
    build() pokračuje:
        pre každú možnosť v self.moznosti:
            vyrob tlačidlo s textom tej možnosti
            nabinduj ho na funkciu hlasuj
            pridaj tlačidlo do vodorovného riadku
            a pridaj ho aj do self.tlacidla
```

**Otázka:** čo musíš zmeniť, keď pribudne štvrtá možnosť „Polievka"? (Iba zoznamy `self.moznosti` a `self.pocty` — o zvyšok sa postará cyklus.)

### Etuda 3 — `hlasuj`: ktoré tlačidlo? (objekt → poradie)

Tlačidlá už nemajú vlastné mená (`self.tlacidlo_ano`…), lebo ich je veľa. Nájdeme ho **podľa objektu** — na ktorom **mieste** v `self.tlacidla` je:

```
    funkcia hlasuj(self, kto_zavolal):
        zisti poradie (index) tlačidla kto_zavolal v self.tlacidla
        pripočítaj 1 k počtu na tom istom mieste v self.pocty
        prepíš stavový nápis
```

- Opäť hľadáme podľa **objektu** (kde v zozname to tlačidlo je), nie podľa textu.
- Nápoveda: zoznam vie povedať poradie prvku (`self.tlacidla.index(kto_zavolal)`).

### Etuda 4 — Prepíš stavový nápis (druhý `for` cyklus)

Stavový nápis treba poskladať zo **všetkých** možností a ich počtov — zasa `for` cyklom:

```
    prepíš nápis:
        prejdi cez možnosti a ich počty a poskladaj text
        napr. „Pizza: 2   Cestoviny: 0   Šalát: 1"
```

**Otázka na premyslenie:** ako by si po kliku **zvýraznil víťaza** (možnosť s najväčším počtom)? (Tu sa zíde `if` vnútri cyklu.)

---

### Na koniec hodiny — over si

- Ako jedna funkcia obslúži **viac** tlačidiel? Podľa čoho zistí, ktoré ju zavolalo — a prečo porovnávame **objekt**, nie text?
- Prečo musí byť počet v `self.` a nie lokálne vo funkcii?
- Kde v okne je **vnorený** layout a načo tam je?
