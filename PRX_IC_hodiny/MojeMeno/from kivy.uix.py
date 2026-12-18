from kivy.app import App
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.boxlayout import BoxLayout

class PrveOknoApp(App):
    def build(self) -> BoxLayout:
        koren = BoxLayout(orientation="vertical")
        koren.add_widget(Label(text="Nadpis", size_hint=(1, 0.8)))   # 80 % výšky
        koren.add_widget(Button(text="Veľké tlačidlo"))              # zvyšok
        return koren

PrveOknoApp().run()
