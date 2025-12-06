import pyxel


class Marcador:
    def __init__(self):
        self.puntos = 0
        self.fallos = 0
        self.max_fallos = 3

    def reiniciar(self, max_fallos):
        self.puntos = 0
        self.fallos = 0
        self.max_fallos = max_fallos

    def sumar_punto(self, cantidad=1):
        self.puntos += cantidad

    def sumar_fallo(self):
        self.fallos += 1

    def restar_fallo(self):
        if self.fallos > 0:
            self.fallos -= 1

    def game_over(self):
        return self.fallos >= self.max_fallos

    def dibujar(self):
        # PUNTUACIÓN
        pyxel.blt(455, 20, 0, 56, 232, 40, 16, 0)
        pyxel.text(460, 25, f"SCORE:{self.puntos}", 0)

        # VIDAS (Cuadrados Verdes vs X Rojas)
        x0, y0 = 10, 5
        separacion = 20

        for i in range(self.max_fallos):
            x = x0 + i * separacion

            # 1. SIEMPRE dibujamos el cuadrado verde (vida disponible o fondo)
            # El color 11 es verde en la paleta estándar de Pyxel
            pyxel.rect(x, y0, 15, 15, 11)

            # 2. SI hemos fallado esta vida, dibujamos la X encima
            # Ejemplo: Si tengo 1 fallo, dibujará la X solo cuando i sea 0.
            if i < self.fallos:
                # Ajusta las coordenadas UV (0, 128) a donde tengas tu sprite de la X
                pyxel.blt(x, y0, 0, 0, 128, 16, 16, 0)