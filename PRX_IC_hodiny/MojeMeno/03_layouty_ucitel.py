# PRX · Téma 03 — Layouty / kontajnery (učiteľská ukážka)
#
# Bez udalostí (žiadny bind), bez cyklov, bez funkcií navyše — iba build()
# skladá strom widgetov cez add_widget(). Spustiť sa dá vždy len JEDNA appka:
# dole nechaj odkomentovaný práve jeden riadok `...App().run()`.

from kivy.app import App
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.anchorlayout import AnchorLayout


# --- Rozcvička ----------------------------------------
# 1) Tlačidlo s nápisom „Klik“ a veľkým písmom
class EtudaApp(App):
    def build(self):
        return Button(
            text="Klik",
            font_size=40,
        )


EtudaApp().run()

# 2) Políčko na heslo
from kivy.app import App
from kivy.uix.textinput import TextInput


class EtudaApp(App):
    def build(self):
        return TextInput(
            hint_text="Heslo",
            password=True,
            multiline=False,
        )


EtudaApp().run()

# 3) Neaktívne tlačidlo
from kivy.app import App
from kivy.uix.button import Button


class EtudaApp(App):
    def build(self):
        return Button(
            text="Nedá sa",
            disabled=True,
        )


EtudaApp().run()

# 4) Farebný, tučný nápis
from kivy.app import App
from kivy.uix.label import Label


class EtudaApp(App):
    def build(self):
        return Label(
            text="Ahoj, toto je môj nápis!",
            bold=True,
            color=(0.2, 0.6, 1, 1),
        )


EtudaApp().run()




# --- Etuda 1/2/3: jeden BoxLayout ----------------------------------------
class BoxApp(App):
    def build(self) -> BoxLayout:
        koren = BoxLayout(orientation="horizontal")   # skús aj "vertical"
        koren.add_widget(Button(text="Jeden"))
        koren.add_widget(Button(text="Dva"))
        koren.add_widget(Button(text="Tri"))
        return koren


# --- Etuda 4: mriežka 2x2 cez GridLayout ----------------------------
class GridApp(App):
    def build(self) -> GridLayout:
        koren = GridLayout(cols=2)
        koren.add_widget(Button(text="A"))
        koren.add_widget(Button(text="B"))
        koren.add_widget(Button(text="C"))
        koren.add_widget(Button(text="D"))
        return koren


# --- Etuda 5: size_hint — nadpis nízky, obsah veľký ----------------------
class SizeHintApp(App):
    def build(self) -> BoxLayout:
        koren = BoxLayout(orientation="vertical")
        koren.add_widget(Label(text="Nadpis", size_hint=(1, 0.2)))
        koren.add_widget(Button(text="Veľké tlačidlo"))
        return koren


# --- Etuda 6: vnáranie — tabuľka 2x2 z vnorených BoxLayoutov -------------
class VnaraneApp(App):
    def build(self) -> BoxLayout:
        koren = BoxLayout(orientation="vertical")

        riadok1 = BoxLayout(orientation="horizontal")
        riadok1.add_widget(Button(text="A"))
        riadok1.add_widget(Button(text="B"))

        riadok2 = BoxLayout(orientation="horizontal")
        riadok2.add_widget(Button(text="C"))
        riadok2.add_widget(Button(text="D"))

        koren.add_widget(riadok1)
        koren.add_widget(riadok2)
        return koren


# --- Pre šikovnejších: AnchorLayout — tlačidlo v strede okna --------------
class StredApp(App):
    def build(self) -> AnchorLayout:
        koren = AnchorLayout(anchor_x="center", anchor_y="center")
        koren.add_widget(Button(text="Som v strede", size_hint=(0.4, 0.2)))
        return koren


# --- Pre šikovnejších: LEN VZHĽAD kalkulačky (žiadne počítanie) -----------
class KalkulackaVzhladApp(App):
    def build(self) -> BoxLayout:
        koren = BoxLayout(orientation="vertical", spacing=10, padding=20)

        nadpis = Label(text="Kalkulačka", font_size="28sp", size_hint=(1, 0.2))

        riadok = BoxLayout(orientation="horizontal", spacing=10)
        riadok.add_widget(TextInput(hint_text="číslo 1", multiline=False))
        riadok.add_widget(Button(text="="))
        riadok.add_widget(TextInput(hint_text="číslo 2", multiline=False))

        vysledok = Label(text="Výsledok: —", font_size="24sp", size_hint=(1, 0.3))

        koren.add_widget(nadpis)
        koren.add_widget(riadok)
        koren.add_widget(vysledok)
        return koren


if __name__ == "__main__":
    # Odkomentuj práve JEDNU appku:
    GridApp().run()
    # BoxApp().run()
    # VnaraneApp().run()
    # SizeHintApp().run()
    # StredApp().run()
    # KalkulackaVzhladApp().run()
