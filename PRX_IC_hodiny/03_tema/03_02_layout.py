from kivy.app import App
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.textinput import TextInput
from kivy.uix.gridlayout import GridLayout


class app_03_02(App):
    def build(self):
        koren = BoxLayout() 
        koren.add_widget(Label(text='ahoj'))
        koren.add_widget(Button(text='klik'))
        koren.add_widget(Button(text='dalsie'))
        return koren

app_03_02().run()