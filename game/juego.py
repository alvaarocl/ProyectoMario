"""
Created by Álvaro Carpintero López nov 2025
Universidad Carlos III de Madrid
"""
import pyxel

class Juego:
    def __init__(self):
        pyxel.init(512, 256, title="Proyecto Mario")
        pyxel.load("../assets/assets.pyxres")

    def update(self):
        pass

    def draw(self):
        pyxel.cls(0)

        #Mario
        pyxel.blt(20, 240, 0, 0, 0, 16, 16, 0)
        #Luigi
        pyxel.blt(492, 240, 0, 16, 16, 16, 16, 0)

        #Camion
        pyxel.blt(20, 20, 0, 0, 64, 48, 32, 0)

        #Cintas
        #Cinta0
        pyxel.blt(179, 240, 0, 0, 152, 64, 16, 0)
        pyxel.blt(253, 240, 0, 0, 152, 64, 16, 0)
        # Cinta1
        pyxel.blt(179, 210, 0, 0, 152, 64, 16, 0)
        pyxel.blt(253, 210, 0, 0, 152, 64, 16, 0)
        # Cinta2
        pyxel.blt(179, 180, 0, 0, 152, 64, 16, 0)
        pyxel.blt(253, 180, 0, 0, 152, 64, 16, 0)
        # Cinta3
        pyxel.blt(179, 150, 0, 0, 152, 64, 16, 0)
        pyxel.blt(253, 150, 0, 0, 152, 64, 16, 0)
        # Cinta4
        pyxel.blt(179, 120, 0, 0, 152, 64, 16, 0)
        pyxel.blt(253, 120, 0, 0, 152, 64, 16, 0)
        # Cinta5
        pyxel.blt(179, 90, 0, 0, 152, 64, 16, 0)
        pyxel.blt(253, 90, 0, 0, 152, 64, 16, 0)
        # Cinta6
        pyxel.blt(179, 60, 0, 0, 152, 64, 16, 0)
        pyxel.blt(253, 60, 0, 0, 152, 64, 16, 0)
        # Cinta7
        pyxel.blt(179, 30, 0, 0, 152, 64, 16, 0)
        pyxel.blt(253, 30, 0, 0, 152, 64, 16, 0)
        # Cinta8
        pyxel.blt(179, 0, 0, 0, 152, 64, 16, 0)
        pyxel.blt(253, 0, 0, 0, 152, 64, 16, 0)

        #Columna central
        pyxel.blt(240, 192, 0, 32, 184, 16, 64, 0)
        pyxel.blt(240, 128, 0, 32, 184, 16, 64, 0)
        pyxel.blt(240, 64, 0, 32, 184, 16, 64, 0)
        pyxel.blt(240, 0, 0, 32, 184, 16, 64, 0)


