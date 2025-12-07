import pyxel


class Paquete:
    def __init__(self, id_paquete: int):
        self.__id = id_paquete

        # Propiedades de estado
        self.__cinta_actual = 0
        self.__piso_paquete = 0
        self.__estado = "spawn"

        # Posición
        self.__x = 0
        self.__y = 0

        # Animación
        self.__anim_frame = 0
        self.__sprites = [(24, 136), (24, 112), (48, 112),
                          (72, 112), (96, 112), (120, 112)]

    # --- Getters y Setters ---
    @property
    def cinta_actual(self) -> int:
        return self.__cinta_actual

    @cinta_actual.setter
    def cinta_actual(self, valor: int):
        self.__cinta_actual = valor

    @property
    def piso_paquete(self) -> int:
        return self.__piso_paquete

    @piso_paquete.setter
    def piso_paquete(self, valor: int):
        self.__piso_paquete = valor

    @property
    def estado(self) -> str:
        return self.__estado

    @estado.setter
    def estado(self, valor: str):
        self.__estado = valor

    @property
    def x(self) -> float:
        return self.__x

    @x.setter
    def x(self, valor: float):
        self.__x = valor

    @property
    def y(self) -> float:
        return self.__y

    @y.setter
    def y(self, valor: float):
        self.__y = valor

    # Metodo para animar el sprite
    def girar(self) -> None:
        if self.__anim_frame < len(self.__sprites) - 1:
            self.__anim_frame += 1

    # Actualizar estado físico (caída)
    def update(self) -> None:
        if self.__estado == "perdido":
            self.__y += 2
            if self.__y > 260:
                self.__estado = "fuera"

    # Dibujar paquete
    def draw(self) -> None:
        if self.__estado in ["invisible", "fuera"]:
            return

        u, v = self.__sprites[self.__anim_frame]
        pyxel.blt(self.__x, self.__y, 0, u, v, 16, 16, 7)