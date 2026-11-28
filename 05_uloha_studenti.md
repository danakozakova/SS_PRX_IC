# PRX · Praktická úloha na skúšanie — Hlasovanie (téma 04/05)

**Čo odovzdávaš:** jeden súbor `app.py` s funkčnou appkou (Kivy).
**Čas:** počas hodiny, samostatne.

## Zadanie

Naprogramuj appku **„Hlasovanie"**. Má dve tlačidlá — **Áno** a **Nie** — a ukazuje, koľkokrát ktoré stlačili.

Appka musí:

1. **Pamätať si dva počty** — koľko „Áno" a koľko „Nie" — každý v **`self.`** (stav appky).
2. Mať **dve tlačidlá**, ktoré sú **obe naviazané na tú istú funkciu** (nie dve rôzne funkcie!). Funkcia podľa toho, **ktoré tlačidlo ju zavolalo**, pripočíta k správnemu počtu.
3. Po každom kliknutí **prepísať nápis** s aktuálnym stavom, napr. `Áno: 3   Nie: 1`.
4. Mať **vnorené usporiadanie**: hlavný zvislý `BoxLayout`, v ňom nápis a **vnorený vodorovný `BoxLayout`** s oboma tlačidlami vedľa seba.

## Ako začať

```
Trieda HlasovanieApp:
    build():
        Zapamätaj si dva počty (oba 0).
        Zvislý BoxLayout:
            - nápis s aktuálnym stavom (odlož si ho do appky)
            - vnorený vodorovný BoxLayout s tlačidlami „Áno" a „Nie" (obe na jednu funkciu)

    funkcia hlasuj(self, instancia):
        Podľa toho, ktoré tlačidlo ma zavolalo, pripočítaj 1 k správnemu počtu.
        Prepíš nápis na aktuálny stav.
```

> **Pomôcka:** ktoré tlačidlo funkciu zavolalo, zistíš z parametra `instancia` — spýtaj sa na jeho text (`instancia.text`).

## Čo hodnotím (20 b)

| Časť | Body |
| --- | --- |
| Appka sa spustí a ukáže okno s nápisom a dvoma tlačidlami | 4 |
| Vnorené layouty (zvislý + vnorený vodorovný s tlačidlami) | 4 |
| Oba počty sú v `self.` (stav appky) | 4 |
| **Jedna** funkcia obslúži **obe** tlačidlá (rozlíšené cez `instancia`) | 5 |
| Nápis sa po kliknutí správne prepisuje | 3 |

## Rozšírenie (bonus +3 b)

Pridaj tretie tlačidlo **„Vynuluj"**, ktoré oba počty vráti na 0.
