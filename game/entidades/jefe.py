import pyxel

class Jefe:
    def __init__(self, intervalo_reparacion: int):
        self.__intervalo = intervalo_reparacion
        self.__activo = False
        self.__timer = 0
        self.__duracion = 60
        self.__lado = "izquierda"
        self.__tipo_enfado = "fallo"

    @property
    def activo(self) -> bool:
        return self.__activo

    # Activar aparición del jefe
    def activar(self, lado: str, tipo: str = "fallo") -> None:
        self.__activo = True
        self.__timer = self.__duracion
        self.__lado = lado
        self.__tipo_enfado = tipo

    # Actualizar temporizador
    def update(self) -> None:
        if self.__activo:
            self.__timer -= 1
            if self.__timer <= 0:
                self.__activo = False

    # Dibujar jefe
    def draw(self) -> None:
        # Fondo
        pyxel.blt(442, 168, 2, 0, 0, 16, 32, 0)
        pyxel.blt(380, 200, 1, 0, 192, 88, 8, 0)

        if not self.__activo:
            return

        # Animación (parpadeo)
        anim_frame = (pyxel.frame_count // 5) % 2

        if anim_frame == 0:
            u_izq, v_izq = 32, 32
            u_der, v_der = 48, 32
        else:
            u_izq, v_izq = 0, 32
            u_der, v_der = 16, 32

        # Dibujar según lado
        if self.__lado == "izquierda":
            pyxel.blt(20, 235, 0, u_izq, v_izq, 16, 16, 0)
        elif self.__lado == "derecha":
            pyxel.blt(425, 185, 0, u_der, v_der, 16, 16, 0)
        elif self.__lado == "ambos":
            pyxel.blt(20, 235, 0, u_izq, v_izq, 16, 16, 0)
            pyxel.blt(425, 185, 0, u_der, v_der, 16, 16, 0)