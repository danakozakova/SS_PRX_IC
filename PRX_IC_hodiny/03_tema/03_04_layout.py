from kivy.app import App
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.textinput import TextInput
from kivy.uix.gridlayout import GridLayout


class app_03_04(App):
    def build(self):
        koren = BoxLayout(orientation="vertical")
        koren.add_widget(Label(text="Nadpis", size_hint=(1, 0.33)))   
        koren.add_widget(Button(text="Veľké tlačidlo", size_hint=(0.7, 0.67)))              
        return koren

app_03_04().run()