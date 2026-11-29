# PRX · Téma 05 — Opakovanie a príklady (udalosti a stav)

**Cieľ:** poriadne si **upevniť** tému 04 — appka, ktorá **reaguje** (`bind` + funkcia) a **pamätá si stav** (`self.`). Dnes zopakujeme, čo vieme, a precvičíme to na **nových príkladoch**. Žiadna nová téma — len nové príklady na prebrané učivo (+ jednoduché `if`).

Pracujeme v `app.py`. Keď niečo nefunguje, prvé je **prečítať chybu v termináli**.

> Spustenie: v termináli VS Code (s aktívnym `.venv`) napíš `python app.py`.

---

## Časť A — Rýchle opakovanie (odpovedz spamäti)

1. Čo robí `tlacidlo.bind(on_press=self.klik)`? A prečo píšeme `self.klik` **bez zátvoriek**?
2. Prečo nápis/políčko **odkladáme do appky** cez `self.`? Čo by sa stalo bez `self.`?
3. Čo je „**stav appky**"? Uveď príklad.
4. V hlavičke `def klik(self, instancia):` — čo je `instancia`? (Dnes ju konečne **využijeme**!)

**Mini-cvičenie (doplň medzery):** počítadlo klikov z minula.

```
Trieda MojaApp:
    build():
        Zapamätaj si počet klikov (na začiatku ___). Vytvor nápis „Klikov: 0" a tlačidlo,
        ktoré pri stlačení zavolá funkciu ___
    funkcia klik(self, instancia):
        zvýši ___ o 1 a prepíše nápis na aktuálny počet
```

---

## Časť B — Príklad 1: počítadlo s **dvoma** tlačidlami (`+1` a `−1`)

Minule malo počítadlo **jedno** tlačidlo. Dnes mu dáme **dve**: `+1` a `−1`. A pozor na trik — **obe tlačidlá naviažeme na tú istú funkciu** `zmen`. Funkcia sa podľa toho, **ktoré tlačidlo ju zavolalo**, rozhodne, či pripočíta alebo odpočíta.

Tu sa konečne hodí parameter **`instancia`**: je to práve to tlačidlo, čo funkciu zavolalo. Vieme sa ho spýtať na jeho text (`instancia.text`), a tak zistiť, ktoré to bolo.

Okno poskladáme **vnorene**: hore nápis, pod ním **vodorovný riadok s dvoma tlačidlami** (vnorený `BoxLayout`).

```
Trieda PocitadloApp:
    build():
        Zapamätaj si počet (na začiatku 0).
        Hlavné okno = zvislý BoxLayout:
            - nápis „Počet: 0" (odlož si ho do appky)
            - vnorený vodorovný BoxLayout:
                - tlačidlo „−1"  (naviaž na funkciu zmen)
                - tlačidlo „+1"  (naviaž na funkciu zmen)

    funkcia zmen(self, instancia):
        Ak text tlačidla, čo ma zavolalo (instancia.text), je „+1", zvýš počet o 1,
        inak zníž počet o 1.
        Prepíš nápis na aktuálny počet.
```

Dve veci na všimnutie:
- **Vnorený layout** — vodorovný `BoxLayout` s tlačidlami vložíme do hlavného zvislého. Presne to opakovanie layoutov z témy 03.
- **`instancia.text`** — takto funkcia zistí, **ktoré** tlačidlo ju spustilo. Jedna funkcia obslúži obe tlačidlá.
- **To `Ak … inak …`** je **jednoduché `if`** — presne tá vec, ktorú sme začali preberať.

**Otázka:** Čo by si zmenil, aby `+1` pripočítalo rovno 10?

---

## Časť C — Príklad 2: **Hlasovanie** (`Áno` / `Nie`)

To isté ako počítadlo, len **dva počty naraz**. Appka **„Hlasovanie"** má dve tlačidlá — **Áno** a **Nie** — a ukazuje, koľkokrát ktoré stlačili.

Appka má:

1. **Pamätať si dva počty** — koľko „Áno" a koľko „Nie" — každý v **`self.`** (stav appky).
2. Mať **dve tlačidlá naviazané na tú istú funkciu** (nie dve rôzne!). Funkcia podľa toho, **ktoré tlačidlo ju zavolalo**, pripočíta k správnemu počtu.
3. Po každom kliknutí **prepísať nápis**, napr. `Áno: 3   Nie: 1`.
4. **Vnorené usporiadanie:** zvislý `BoxLayout`, v ňom nápis a **vnorený vodorovný `BoxLayout`** s oboma tlačidlami vedľa seba.

```
Trieda HlasovanieApp:
    build():
        Zapamätaj si dva počty (oba 0).
        Zvislý BoxLayout:
            - nápis s aktuálnym stavom (odlož si ho do appky)
            - vnorený vodorovný BoxLayout s tlačidlami „Áno" a „Nie" (obe na jednu funkciu)

    funkcia hlasuj(self, instancia):
        Podľa toho, ktoré tlačidlo ma zavolalo (instancia.text), pripočítaj 1 k správnemu počtu.
        Prepíš nápis na aktuálny stav.
```

> **Pomôcka:** ktoré tlačidlo funkciu zavolalo, zistíš z parametra `instancia` — spýtaj sa na jeho text (`instancia.text`).

---

## Časť D — Rozšírenia (ak zvýši čas)

1. **Vynuluj.** Pridaj tretie tlačidlo „Vynuluj", ktoré počet(y) vráti na 0.
2. **Nespadni pod nulu.** Uprav funkciu tak, aby počet nikdy neklesol pod 0. (Tu sa hodí **`if`**: „ak je počet väčší ako 0, až potom odpočítaj".)
3. **Chlapci / Dievčatá.** Sprav z „Hlasovania" počítadlo „Chlapci" a „Dievčatá", každé so **svojím** počtom (`self.chlapci`, `self.dievcata`) — ale stále **jedna** funkcia.

---

### Na koniec hodiny — over si

- Ako jedna funkcia obslúži **dve** rôzne tlačidlá? (Podľa čoho zistí, ktoré ju zavolalo?)
- Prečo musí byť počet v `self.` a nie lokálne vo funkcii?
- Kde v okne je **vnorený** layout a načo tam je?
