from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput


class mojaApka(App):
    def build(self):
        # zapamatanie si moznosti a poctov hlasov
        self.moznosti = ["Pizza", "Cestoviny", "Šalát", "Kurča"]
        self.pocty = [0] * len(self.moznosti)
        self.tlacidla = []
        self.vysledky = self.sprav_label_vysledky()

        # layout
        plocha = BoxLayout(orientation = "vertical", padding = 20, spacing = 10)
        label_h = Label(text = "Hlasuj za jedlo:")
        plocha.add_widget(label_h)

        box_tlacidla = BoxLayout(orientation = "horizontal")
        self.tlacidla = []
        for m in self.moznosti:
            tlacidlo = Button(text = m)
            tlacidlo.bind(on_press = self.hlasuj)
            self.tlacidla.append(tlacidlo)
            box_tlacidla.add_widget(tlacidlo)
        plocha.add_widget(box_tlacidla)

        self.label_hlasy = Label(text = self.vysledky)
        plocha.add_widget(self.label_hlasy)
        return plocha

    def sprav_label_vysledky(self) -> str:
        pocet = len(self.moznosti)
        vypisujem_text = ""
        for idx in range(pocet):
            vypisujem_text += self.moznosti[idx]
            vypisujem_text += ": "
            vypisujem_text += str(self.pocty[idx])
            vypisujem_text += "   "
        return vypisujem_text

    def hlasuj(self, kto_zavolal):
        #print('pred: ', self.pocty)
        #print('zavolal', kto_zavolal)
        #print('index',self.tlacidla.index(kto_zavolal))
        index_co_ma_zavolal = self.tlacidla.index(kto_zavolal)
        self.pocty[index_co_ma_zavolal] +=1
        #print('po:', self.pocty)
        self.label_hlasy.text = self.sprav_label_vysledky()
        
mojaApka().run()