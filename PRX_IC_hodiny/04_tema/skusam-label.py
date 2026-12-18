
from kivy.app import App
from kivy.uix.button import Button
from kivy.uix.label import Label

class PrveOknoApp(App):
    def build(self):
        return Label(text="Ahoj, Kivy!", font_size="40sp", color=(0.2, 0.6, 1, 1))

PrveOknoApp().run()