from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput


class mojaApka(App):
    def build(self):
        plocha = BoxLayout(orientation = "vertical", padding = 20, spacing = 10)
        l_hlas = Label(text = "Hlasovanie", font_size = 30, height = 50)
        plocha.add_widget(l_hlas)

        bl_tlac = BoxLayout(orientation = "horizontal", spacing = 10, height = 50)
        self.tl_ano = Button(text = "Áno", font_size = 20)
        self.tl_ano.bind(on_press = self.hlasuj)
        self.tl_nie = Button(text = "Nie", font_size = 20)
        self.tl_nie.bind(on_press = self.hlasuj)   
        tl_vynuluj = Button(text = "Vynuluj", font_size = 20)
        tl_vynuluj.bind(on_press = self.vynuluj)
        bl_tlac.add_widget(self.tl_ano)
        bl_tlac.add_widget(self.tl_nie)
        bl_tlac.add_widget(tl_vynuluj)
        plocha.add_widget(bl_tlac)

        l_stav = Label(text = "Stav", font_size = 20, height = 50)
        plocha.add_widget(l_stav)

        bl_lab = BoxLayout(orientation = "horizontal", spacing = 10, height = 50)
        self.pocet_ano = 0
        self.l_ano = Label(text = f"Áno: {self.pocet_ano}", font_size = 20)
        self.pocet_nie = 0
        self.l_nie = Label(text = f"Nie: {self.pocet_nie}", font_size = 20)
        bl_lab.add_widget(self.l_ano)
        bl_lab.add_widget(self.l_nie)    
        plocha.add_widget(bl_lab)

        return plocha

    def hlasuj(self, kto_zavolal):
        if kto_zavolal == self.tl_ano:
           self.pocet_ano += 1
           self.l_ano.text = f"Ano: {self.pocet_ano}"
        elif kto_zavolal == self.tl_nie:
           self.pocet_nie += 1
           self.l_nie.text = f"Nie: {self.pocet_nie}"

    def vynuluj(self, kto_zavolal):
        self.pocet_ano = 0
        self.pocet_nie = 0
        self.l_ano.text = f"Ano: {self.pocet_ano}"
        self.l_nie.text = f"Nie: {self.pocet_nie}"

mojaApka().run()