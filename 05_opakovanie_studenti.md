# PRX · Téma 05 — Opakovanie a príklad (udalosti a stav)

**Cieľ:** poriadne si **upevniť** tému 04 — appka, ktorá **reaguje** (`bind` + funkcia) a **pamätá si stav** (`self.`). Dnes zopakujeme, čo vieme, a postavíme jeden **väčší príklad**, ktorý ťa pripraví na **praktické skúšanie**.

Pracujeme v `app.py`. Keď niečo nefunguje, prvé je **prečítať chybu v termináli**.

> Spustenie: v termináli VS Code (s aktívnym `.venv`) napíš `python app.py`.

---

## Časť A — Rýchle opakovanie (odpovedz spamäti)

1. Čo robí `tlacidlo.bind(on_press=self.klik)`? A prečo píšeme `self.klik` **bez zátvoriek**?
2. Prečo nápis/políčko **odkladáme do appky** cez `self.`? Čo by sa stalo bez `self.`?
3. Čo je „**stav appky**"? Uveď príklad.
4. V hlavičke `def klik(self, kto_klikol):` — čo je `kto_klikol`? (Dnes ju konečne **využijeme**!)

**Mini-cvičenie (slovne sformuluj, čo chýba na miestach ____):** počítadlo klikov z minula.

```
Trieda MojaApp:
    build():
        Zapamätaj si počet klikov (na začiatku nastav počítadlo na ___).
        Vytvor nápis „Klikov: 0" a tlačidlo,
        ktoré pri stlačení zavolá funkciu ___
    funkcia klik(self, kto_klikol):
        ___ sa zvýši o 1 a prepíše nápis na aktuálny počet
```

---

## Časť B — Príklad: počítadlo s **dvoma** tlačidlami (`+1` a `−1`)

Minule malo počítadlo **jedno** tlačidlo. Dnes mu dáme **dve**: `+1` a `−1`. A pozor na trik — **obe tlačidlá naviažeme na tú istú funkciu** `zmen`. Funkcia sa podľa toho, **ktoré tlačidlo ju zavolalo**, rozhodne, či pripočíta alebo odpočíta.

Tu sa konečne hodí parameter **`kto_klikol`**: je to práve to tlačidlo, čo funkciu zavolalo. Vieme sa ho spýtať na jeho text (`kto_klikol.text`), a tak zistiť, ktoré to bolo.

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

    funkcia zmen(self, kto_klikol):
        Ak text tlačidla, čo ma zavolalo (kto_klikol.text), je „+1", zvýš počet o 1,
        inak zníž počet o 1.
        Prepíš nápis na aktuálny počet.
```

Dve veci na všimnutie:
- **Vnorený layout** — vodorovný `BoxLayout` s tlačidlami vložíme do hlavného zvislého. Presne to opakovanie layoutov z témy 03.
- **`kto_klikol.text`** — takto funkcia zistí, **ktoré** tlačidlo ju spustilo. Jedna funkcia obslúži obe tlačidlá.

**Otázka:** Čo by si zmenil, aby `+1` pripočítalo rovno 10?

---

## Časť C — Rozšírenia (ak zvýši čas)

1. **Vynuluj.** Pridaj tretie tlačidlo „Vynuluj", ktoré počet vráti na 0. (Môže mať vlastnú funkciu, alebo ho šikovne zapoj do `zmen`.)
2. **Nespadni pod nulu.** Uprav `zmen` tak, aby počet nikdy neklesol pod 0.
3. **Dve počítadlá.** Namiesto `+1`/`−1` sprav tlačidlá „Chlapci" a „Dievčatá", každé so **svojím** počtom (`self.chlapci`, `self.dievcata`) — ale stále **jedna** funkcia `zmen`. (Toto je presne štýl úlohy na skúšanie!)

---

### Na koniec hodiny — over si

- Ako jedna funkcia obslúži **dve** rôzne tlačidlá? (Podľa čoho zistí, ktoré ju zavolalo?)
- Prečo musí byť počet v `self.` a nie lokálne vo funkcii?
- Kde v okne je **vnorený** layout a načo tam je?

> **Nabudúce (praktické skúšanie):** dostaneš podobnú úlohu — appka s **vnorenými** layoutmi, **dve tlačidlá na jednu funkciu** a **premenná uložená v `self.`**. Dnešný príklad je presne tréning naň.
