"""
Created by Álvaro Carpintero López nov 2025
Universidad Carlos III de Madrid
"""

import pyxel

class Marcador:
    def __init__(self, puntos: int, fallos: int, fallos_max: int):
        self.__puntos = 0
        self.__fallos = 0
        self.__fallos_max = 3

    def sumar_punto(self):
        self.__puntos += 1

    def sumar_fallo(self):
        self.__fallos += 1

    def reiniciar(self):
        self.__puntos = 0
        self.__fallos = 0

    def game_over(self):
        return self.__fallos > self.__fallos_max

    def dibujar(self):
        pyxel.text(475, 5, f"{self.__puntos}", 7)

        x0 = 10
        y0 = 5
        tam = 8
        sep = 10
        for i in range(self.__fallos_max):
            x = x0 + i * sep
            pyxel.rectb(x, y0, tam, tam, 8)

            if i < self.__fallos:
                pyxel.rect(x, y0, tam, tam, 2)
            else:
                pyxel.rect(x, y0, tam, tam, 11)
