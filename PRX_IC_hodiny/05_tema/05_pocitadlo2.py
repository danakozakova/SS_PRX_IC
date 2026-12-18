from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput


class mojaApka(App):
    def build(self):
        plocha = BoxLayout(orientation = "horizontal", padding = 20, spacing = 10)

        self.pocet = 0;
        self.label_pocet = Label(text = "Počet: 0", font_size ="30sp")
        plocha.add_widget(self.label_pocet)

        tlacidla = BoxLayout(orientation = "vertical", padding = 25, spacing = 25)
        
        self.tlacidlo_plus1 = Button(text = "+ 1") # tlacidlo +1
        self.tlacidlo_plus1.bind(on_press = self.zmen)        
        tlacidla.add_widget(self.tlacidlo_plus1)

        self.tlacidlo_minus1 = Button(text = "- 1") # tlacidlo -1
        self.tlacidlo_minus1.bind(on_press = self.zmen)
        tlacidla.add_widget(self.tlacidlo_minus1)
        
        plocha.add_widget(tlacidla) # boxplot s tlacidlami +1/-1 pridat do plochy
              
        return plocha

    def zmen(self, kto_zavolal):
        if kto_zavolal == self.tlacidlo_plus1:
            # self.pocet = self.pocet + 1
            self.pocet += 1
        elif kto_zavolal == self.tlacidlo_minus1:
            self.pocet -= 1

        self.label_pocet.text = f"Počet: {self.pocet}"

mojaApka().run()
