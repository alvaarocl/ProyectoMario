import pyxel


class Escenario:
    def __init__(self, nivel_id: int):
        self.__nivel_id = nivel_id

    # Fondo (se dibuja primero)
    def draw_fondo(self) -> None:
        self.draw_suelo_y_paredes()
        self.draw_plataformas_y_escaleras()

    # Frente (se dibuja al final)
    def draw_frente(self) -> None:
        self.draw_salida_cajas()
        self.draw_columna_central()

    def draw_suelo_y_paredes(self) -> None:
        pyxel.blt(155, 240, 2, 16, 48, 32, 16, 6)
        pyxel.blt(310, 240, 2, 16, 48, 32, 16, 6)
        pyxel.blt(360, 240, 2, 16, 48, 32, 16, 6)

        pyxel.blt(88, 240, 2, 0, 48, 16, 16, 6)
        pyxel.blt(102, 229, 2, 16, 48, 32, 16, 6)
        pyxel.blt(56, 240, 2, 16, 48, 32, 16, 6)
        pyxel.blt(24, 240, 2, 16, 48, 32, 16, 6)
        pyxel.blt(0, 240, 2, 16, 48, 32, 16, 6)

    def draw_salida_cajas(self) -> None:
        pyxel.blt(383, 225, 1, 0, 168, 80, 16, 0)
        pyxel.blt(432, 225, 1, 0, 168, 80, 16, 0)
        pyxel.blt(480, 224, 1, 16, 0, 32, 32, 0)

    def draw_columna_central(self) -> None:
        for y in [192, 128, 64, 0]:
            pyxel.blt(240, y, 0, 32, 184, 16, 64, 0)

    def draw_plataformas_y_escaleras(self) -> None:
        rangos = {1: (2, 3), 2: (3, 4), 3: (4, 5), 4: (2, 3)}
        if self.__nivel_id not in rangos:
            return

        rango_escaleras, rango_plataformas = rangos[self.__nivel_id]

        # Escaleras
        y1, y2 = 245, 260
        for _ in range(rango_escaleras):
            x1, x2 = 145, 340
            u, v, w, h = 0, 104, 16, 16
            y1 -= 41;
            y2 -= 41
            pyxel.blt(x1, y1, 0, u, v, w, h, 0)
            pyxel.blt(x2, y2, 0, u, v, w, h, 0)

        # Plataformas
        y1, y2 = 280, 280
        for i in range(rango_plataformas):
            x1, x2 = 130, 340
            u, v, w, h = 0, 136, 32, 8
            if i % 2 == 0:
                y1 -= 41;
                y2 -= 41
            else:
                if i == 1:
                    y1 -= 41; y2 -= 25
                else:
                    y1 -= 41; y2 -= 41

            pyxel.blt(x1, y1, 1, u, v, w, h, 0)
            pyxel.blt(x2, y2, 1, u, v, w, h, 0)