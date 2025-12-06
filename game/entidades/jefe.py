import pyxel


class Jefe:
    def __init__(self, intervalo_reparacion):
        self.intervalo = intervalo_reparacion

        self.tipo_enfado = "fallo"

        self.activo = False
        self.timer = 0
        self.duracion = 60
        self.lado = "izquierda"  # "izquierda" o "derecha" (posición en pantalla)
        self.tipo_enfado = "fallo"  # NUEVO: "fallo" o "vuelta"

    def activar(self, lado, tipo="fallo"):
        self.activo = True
        self.timer = self.duracion
        self.lado = lado
        self.tipo_enfado = tipo  # Guardamos el motivo

    def update(self):
        if self.activo:
            self.timer -= 1
            if self.timer <= 0:
                self.activo = False

    def draw(self):
        # Fondo tranquilo siempre
        pyxel.blt(442, 168, 2, 0, 0, 16, 32, 0)
        pyxel.blt(380, 200, 1, 0, 192, 88, 8, 0)

        # SI EL JEFE ESTÁ ACTIVO
        if self.activo:

            # 1. COORDENADAS SEGÚN EL TIPO DE ENFADO
            # (TÚ CAMBIAS ESTOS NÚMEROS POR TUS SPRITES)
            if self.tipo_enfado == "fallo":
                u, v = 16, 32  # Cara de "¡Has fallado!"
            else:  # "vuelta"
                u, v = 32, 32  # Cara de "¡A trabajar!" (Sprite distinto)

            # 2. DIBUJAR EN EL LADO CORRESPONDIENTE
            if self.lado == "derecha":
                # Dibuja a la derecha
                pyxel.blt(425, 185, 0, u, v, 16, 16, 0)
            else:
                # Dibuja a la izquierda
                pyxel.blt(20, 235, 0, u, v, 16, 16, 0)