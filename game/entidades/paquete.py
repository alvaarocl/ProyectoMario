import pyxel


class Paquete:
    def __init__(self, id_paquete: int):
        self.id = id_paquete
        self.cinta_actual = 0
        self.piso_paquete = 0
        self.estado = "spawn"

        self.x = 0
        self.y = 0

        # Animación
        self.anim_frame = 0
        self.sprites = [(24, 136), (24, 112), (48, 112), (72, 112), (96, 112),
                        (120, 112)]

    def girar(self):
        """Avanza la animación de giro sin reiniciar al principio"""
        # CORRECCIÓN: Usamos un IF en vez de módulo (%)
        # Si el frame actual es menor que el último índice disponible, avanzamos.
        # Si ya estamos en el último, no hacemos nada (se queda congelado en el sprite final).
        if self.anim_frame < len(self.sprites) - 1:
            self.anim_frame += 1

    def update(self):
        if self.estado == "perdido":
            self.y += 2
            if self.y > 260:
                self.estado = "fuera"

    def draw(self):
        if self.estado in ["invisible", "fuera"]:
            return

        u, v = self.sprites[self.anim_frame]
        pyxel.blt(self.x, self.y, 0, u, v, 16, 16, 7)