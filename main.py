"""
Created by Álvaro Carpintero López nov 2025
Universidad Carlos III de Madrid
"""
from game.juego import Juego
import pyxel

juego = Juego()
pyxel.run(juego.update, juego.draw)
