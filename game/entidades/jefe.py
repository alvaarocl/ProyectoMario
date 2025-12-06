import pyxel

class Jefe:
    def __init__(self, intervalo_reparacion):
        self.intervalo = intervalo_reparacion

        self.activo = False
        self.timer = 0
        self.duracion = 60
        self.lado = "izquierda"  # "izquierda" o "derecha"

    def activar(self, lado):
        self.activo = True
        self.timer = self.duracion
        self.lado = lado

    def update(self):
        if self.activo:
            self.timer -= 1
            if self.timer <= 0:
                self.activo = False

    def draw(self):
        # Fondo tranquilo siempre
        pyxel.blt(442, 168, 2, 0, 0, 16, 32, 0)
        pyxel.blt(380, 200, 1, 0, 192, 88, 8, 0)

        # Jefe enfadado
        if self.activo:
            if self.lado == "derecha":
                pyxel.blt(425, 185, 0, 16, 32, 16, 16, 0)
            else:
                pyxel.blt(20, 235, 0, 0, 32, 16, 16, 0)