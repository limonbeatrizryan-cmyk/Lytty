from kivy.app import App
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.image import Image
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.core.audio import SoundLoader

class Juego(FloatLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.puntos = 0
        self.en_casa_dragon = False

        self.musica_fondo = SoundLoader.load("musica-fondo.mp3")
        self.musica_dragon = SoundLoader.load("musica-dragon.mp3")

        if self.musica_fondo:
            self.musica_fondo.loop = True
            self.musica_fondo.play()

        self.titulo = Label(
            text="EL GATO GRITON",
            font_size="32sp",
            bold=True,
            size_hint=(1, 0.12),
            pos_hint={"x": 0, "top": 1},
        )
        self.add_widget(self.titulo)

        self.gato = Image(
            source="nivel.jpg",
            size_hint=(0.85, 0.5),
            pos_hint={"center_x": 0.5, "center_y": 0.58},
            allow_stretch=True,
            keep_ratio=True,
        )
        self.add_widget(self.gato)

        self.texto = Label(
            text="Toca al gato para que grite\nPuntos: 0",
            font_size="22sp",
            halign="center",
            size_hint=(1, 0.15),
            pos_hint={"x": 0, "y": 0.18},
        )
        self.add_widget(self.texto)

        self.boton_tocar = Button(
            text="GRITAR",
            font_size="24sp",
            size_hint=(0.42, 0.1),
            pos_hint={"x": 0.05, "y": 0.04},
        )
        self.boton_tocar.bind(on_press=self.gritar)
        self.add_widget(self.boton_tocar)

        self.boton_dragon = Button(
            text="Casa del dragon",
            font_size="20sp",
            size_hint=(0.42, 0.1),
            pos_hint={"right": 0.95, "y": 0.04},
        )
        self.boton_dragon.bind(on_press=self.cambiar_lugar)
        self.add_widget(self.boton_dragon)

    def gritar(self, instance):
        self.puntos += 1
        if self.en_casa_dragon:
            self.texto.text = "El dragon escucha el grito\nPuntos: " + str(self.puntos)
        else:
            self.texto.text = "AAAAAH\nPuntos: " + str(self.puntos)

    def cambiar_lugar(self, instance):
        self.en_casa_dragon = not self.en_casa_dragon
        if self.en_casa_dragon:
            self.titulo.text = "CASA DEL DRAGON"
            self.boton_dragon.text = "Salir de la casa"
            self.texto.text = "Entraste a la casa del dragon\nPuntos: " + str(self.puntos)
            if self.musica_fondo:
                self.musica_fondo.stop()
            if self.musica_dragon:
                self.musica_dragon.loop = True
                self.musica_dragon.play()
        else:
            self.titulo.text = "EL GATO GRITON"
            self.boton_dragon.text = "Casa del dragon"
            self.texto.text = "Volviste con el gato\nPuntos: " + str(self.puntos)
            if self.musica_dragon:
                self.musica_dragon.stop()
            if self.musica_fondo:
                self.musica_fondo.loop = True
                self.musica_fondo.play()

class MiApp(App):
    def build(self):
        return Juego()

if __name__ == "__main__":
    MiApp().run()
