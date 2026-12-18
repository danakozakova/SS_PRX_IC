from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput


class mojaApka(App):
    def build(self):
        self.moznosti = ["Pizza", "Cestoviny", "Šalát", "Kurča"]
        self.pocty = [0] * len(self.moznosti)
        self.tlacidla = []

        self.sprav_label_vysledky()
        
        plocha = BoxLayout(orientation = "vertical", padding = 20, spacing = 10)
        return plocha

    def sprav_label_vysledky(self):
        pocet = len(self.moznosti)
        for idx in range(pocet):
            print(idx)
            print(self.moznosti[idx])
            print(self.pocty[idx])
        
mojaApka().run()