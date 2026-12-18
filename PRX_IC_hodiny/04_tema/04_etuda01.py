from kivy.app import App
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.boxlayout import BoxLayout

class MojaApp(App):
    def build(self) -> BoxLayout:
        koren = BoxLayout(orientation='vertical')

        self.label_na_vypis = Label(text="text")
        koren.add_widget(self.label_na_vypis)

        moje_tlacidlo = Button(text="Klikni ma")
        moje_tlacidlo.bind(on_press = self.klik)

        moje_tlacidlo2 = Button(text = "tiez ma klikni")
        moje_tlacidlo2.bind(on_press = self.klik)
         
        koren.add_widget(moje_tlacidlo)
        koren.add_widget(moje_tlacidlo2)
        return koren

    def klik(self, ktore_tlacidlo):
        self.label_na_vypis.text = "Ano, klikol si"

MojaApp().run()