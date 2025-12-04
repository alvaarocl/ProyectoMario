"""
Created by Álvaro Carpintero López nov 2025
Universidad Carlos III de Madrid
"""
import pyxel
from game.juego import Juego


juego = Juego()
pyxel.run(juego.update, juego.draw)







