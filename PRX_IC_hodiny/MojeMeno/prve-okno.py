from kivy.app import App
from kivy.uix.button import Button


class PrveOknoApp(App):
    def build(self):
        return Button(text="Klikni!", 
                      font_size="40sp",
                      color=(0.2, 0.6, 1, 1))


PrveOknoApp().run()