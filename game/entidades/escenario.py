import pyxel

class Escenario:
    def __init__(self, nivel_id: int):
        self.nivel_id = nivel_id

    #FONDO (Se dibuja PRIMERO)
    def draw_fondo(self):
        self._draw_suelo_y_paredes()
        self._draw_plataformas_y_escaleras()

    #FRENTE (Se dibuja al final para que aparezca por encima)
    def draw_frente(self):
        self._draw_salida_cajas()      # Salida
        self._draw_columna_central()   # Columna gris

    #Dibuja la base del escenario
    def _draw_suelo_y_paredes(self):
        # Caída cajas (suelo/fondo donde caen)
        pyxel.blt(155, 240, 2, 16, 48, 32, 16, 6)
        pyxel.blt(310, 240, 2, 16, 48, 32, 16, 6)
        pyxel.blt(360, 240, 2, 16, 48, 32, 16, 6)

        #Ventana
        pyxel.blt(410, 70, 0, 88, 0, 16, 16, 10)

        # Escaleras decorativas
        pyxel.blt(88, 240, 2, 0, 48, 16, 16, 6)
        pyxel.blt(102, 229, 2, 16, 48, 32, 16, 6)
        pyxel.blt(56, 240, 2, 16, 48, 32, 16, 6)
        pyxel.blt(24, 240, 2, 16, 48, 32, 16, 6)
        pyxel.blt(0, 240, 2, 16, 48, 32, 16, 6)

    def _draw_salida_cajas(self):
        pyxel.blt(383, 225, 1, 0, 168, 80, 16, 0)     # ESTOS son los gráficos que deben tapar a la caja al salir
        pyxel.blt(432, 225, 1, 0, 168, 80, 16, 0)
        pyxel.blt(480, 224, 1, 16, 0, 32, 32, 0)      # Este es el bloque final de salida

    #Dibuja la columna central
    def _draw_columna_central(self):
        for y in [192, 128, 64, 0]:
            pyxel.blt(240, y, 0, 32, 184, 16, 64, 0)

    #Dibuja plataformas y escaleras
    def _draw_plataformas_y_escaleras(self):
        rangos = {1: (2, 3), 2: (3, 4), 3: (4, 5), 4: (2, 3)}
        if self.nivel_id not in rangos: return
        rango_escaleras, rango_plataformas = rangos[self.nivel_id]

        # Escaleras
        y1, y2 = 245, 260
        for i in range(rango_escaleras):
            x1, x2 = 145, 340
            u, v, w, h = 0, 104, 16, 16
            y1 -= 41; y2 -= 41
            pyxel.blt(x1, y1, 0, u, v, w, h, 0)
            pyxel.blt(x2, y2, 0, u, v, w, h, 0)

        # Plataformas
        y1, y2 = 280, 280
        for i in range(rango_plataformas):
            x1, x2 = 130, 340
            u, v, w, h = 0, 136, 32, 8
            if i % 2 == 0:
                y1 -= 41; y2 -= 41
            else:
                if i == 1: y1 -= 41; y2 -= 25
                else: y1 -= 41; y2 -= 41
            pyxel.blt(x1, y1, 1, u, v, w, h, 0)
            pyxel.blt(x2, y2, 1, u, v, w, h, 0)