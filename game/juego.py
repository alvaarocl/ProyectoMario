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
        pyxel.cls(6)

        #Mario
        pyxel.blt(20, 240, 0, 0, 0, 16, 16, 0)
        #Luigi
        pyxel.blt(492, 240, 0, 16, 16, 16, 16, 0)
        #Camion
        pyxel.blt(20, 20, 0, 0, 64, 48, 32, 0)
        #Puerta
        pyxel.blt(5, 224, 2, 0, 0, 16, 32, 0)

        #Cintas
        y = 240
        for i in range(9):
            if i % 2 == 0:
                x1, x2 = 179, 253
                u, v, w ,h = 0, 144, 72, 16
            else:
                x1, x2 = 171, 253
                u, v, w, h = 0, 168, 80, 16
            pyxel.blt(x1, y, 1, u, v, w, h, 0)
            pyxel.blt(x2, y, 1, u, v, w, h, 0)
            y -= 30

        #Plataformas
        y = 240
        for i in range(9):
            if i % 2 == 0:
                x1, x2 = 102, 362
                u, v, w ,h = 0, 128, 48, 8
            else:
                x1, x2 = 114, 354
                u, v, w, h = 0, 136, 32, 8
            pyxel.blt(x1, y, 1, u, v, w, h, 0)
            pyxel.blt(x2, y, 1, u, v, w, h, 0)
            y -= 30

        #Escaleras
        y = 240
        for i in range(9):
            if i % 2 == 0:
                x1, x2 = 102, 362
                u, v, w ,h = 0, 104, 16, 16
            else:
                x1, x2 = 114, 354
                u, v, w, h = 0, 104, 16, 16
            pyxel.blt(x1, y, 0, u, v, w, h, 0)
            pyxel.blt(x2, y, 0, u, v, w, h, 0)
            y -= 30

        #Columna central
        for y in [192, 128, 64, 0]:
            pyxel.blt(240, y, 0, 32, 184, 16, 64, 0)


