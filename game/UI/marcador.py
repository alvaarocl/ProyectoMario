import pyxel


class Marcador:
    def __init__(self):
        self.puntos = 0
        self.fallos = 0
        self.max_fallos = 3

    #Reiniciar puntuacion y fallos
    def reiniciar(self, max_fallos):
        self.puntos = 0
        self.fallos = 0
        self.max_fallos = max_fallos

    #Sumar punto al marcador
    def sumar_punto(self, cantidad=1):
        self.puntos += cantidad

    #Sumar fallo al marcador
    def sumar_fallo(self):
        self.fallos += 1

    #Restar fallo al marcador
    def restar_fallo(self):
        if self.fallos > 0:
            self.fallos -= 1

    #Definir game over
    def game_over(self):
        return self.fallos >= self.max_fallos

    #Dibujar marcador y vidas
    def dibujar(self):

        # PUNTUACIÓN
        pyxel.blt(455, 20, 0, 56, 232, 40, 16, 0)
        pyxel.text(460, 25, f"SCORE:{self.puntos}", 0)

        # VIDAS
        x0, y0 = 10, 5
        separacion = 20

        for i in range(self.max_fallos):
            x = x0 + i * separacion

            #Dibujamos el cuadrado verde
            pyxel.rect(x, y0, 15, 15, 11)

            # Dibujamos la X encima
            if i < self.fallos:
                pyxel.blt(x, y0, 0, 0, 128, 16, 16, 0)