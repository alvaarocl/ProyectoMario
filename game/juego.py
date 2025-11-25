"""
Created by Álvaro Carpintero López nov 2025
Universidad Carlos III de Madrid
"""
import pyxel

import pyxel

class Juego:
    def __init__(self):
        pyxel.init(512, 256, title="Proyecto Mario")
        pyxel.images[0].load(0, 0, "../assets/background.png")

    def update(self):
        pass  # de momento no haces nada aquí

    def draw(self):
        pyxel.cls(0)
        pyxel.blt(0, 0, 0, 0, 0, 512, 256)