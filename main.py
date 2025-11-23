"""
Created by Álvaro Carpintero López nov 2025
Universidad Carlos III de Madrid
"""
from game.juego import Game
import pyxel

juego = Game()
pyxel.run(juego.update, juego.draw)
