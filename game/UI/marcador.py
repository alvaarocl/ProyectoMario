import pyxel


class Marcador:
    def __init__(self):
        # Atributos privados
        self.__puntos = 0
        self.__fallos = 0
        self.__max_fallos = 3

    @property
    def puntos(self):
        return self.__puntos

    # Reiniciar puntuacion y fallos
    def reiniciar(self, max_fallos: int):
        self.__puntos = 0
        self.__fallos = 0
        self.__max_fallos = max_fallos

    # Sumar punto al marcador
    def sumar_punto(self, cantidad: int = 1):
        self.__puntos += cantidad

    # Sumar fallo al marcador
    def sumar_fallo(self):
        self.__fallos += 1

    # Restar fallo (recuperar vida)
    def restar_fallo(self):
        if self.__fallos > 0:
            self.__fallos -= 1

    # Verificar si hemos perdido
    def check_game_over(self):
        return self.__fallos >= self.__max_fallos

    # Dibujar marcador y vidas
    def dibujar(self):
        # Puntuación
        pyxel.blt(455, 20, 0, 56, 232, 40, 16, 0)
        pyxel.text(460, 25, f"SCORE:{self.__puntos}", 0)

        # Vidas
        x0, y0 = 10, 5
        separacion = 20

        for i in range(self.__max_fallos):
            x = x0 + i * separacion

            # Dibujamos el cuadrado verde (fondo)
            pyxel.rect(x, y0, 15, 15, 11)

            # Dibujamos la X encima si está fallado
            if i < self.__fallos:
                pyxel.blt(x, y0, 0, 0, 128, 16, 16, 0)