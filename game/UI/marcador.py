"""
Created by Álvaro Carpintero López nov 2025
Universidad Carlos III de Madrid
"""

import pyxel

class Marcador:
    def __init__(self, puntos: int = 0, fallos: int = 0, fallos_max: int = 3):
        self.__puntos = puntos
        self.__fallos = fallos
        self.__fallos_max = fallos_max

    def sumar_punto(self):
        self.__puntos += 1

    def sumar_fallo(self):
        self.__fallos += 1

    def reiniciar(self):
        self.__puntos = 0
        self.__fallos = 0

    def puntos(self):
        return self.__puntos

    def fallos(self):
        return self.__fallos

    def game_over(self):
        return self.__fallos >= self.__fallos_max

    def dibujar(self):
        # Dibujar puntos (arriba a la derecha)
        pyxel.text(475, 5, f"{self.__puntos}", 7)

        # Dibujar fallos (3 cuadrados)
        x0 = 10
        y0 = 5
        tam = 8
        sep = 10

        for i in range(self.__fallos_max):
            x = x0 + i * sep
            pyxel.rectb(x, y0, tam, tam, 8)

            if i < self.__fallos:
                pyxel.rect(x, y0, tam, tam, 2)  # Fallo
            else:
                pyxel.rect(x, y0, tam, tam, 11) # Vacío
