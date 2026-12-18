from kivy.app import App
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.boxlayout import BoxLayout

class PrveOknoApp(App):
    def build(self) -> BoxLayout:
        koren = BoxLayout(orientation="horizontal")
        koren.add_widget(Button(text="Jeden"))
        koren.add_widget(Button(text="Dva"))
        koren.add_widget(Button(text="Tri"))
        return koren

PrveOknoApp().run()