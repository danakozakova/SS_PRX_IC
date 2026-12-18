from kivy.app import App
from kivy.uix.button import Button

class MojaAppa(App):
    def build(self) -> Button:
        return Button(text="Vitaj na skúške", font_size="40sp",color=(0.1,0.2,0.9))

MojaAppa().run()