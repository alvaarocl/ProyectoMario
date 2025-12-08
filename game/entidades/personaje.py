import pyxel


class Personaje:
    def __init__(self, tipo: str, x: int, pisos: list, k_up: int, k_down: int):
        self.__tipo = tipo
        self.__x = x
        self.__pisos = pisos
        self.__piso_idx = 0
        self.__y = self.__pisos[0]

        self.__k_up = k_up
        self.__k_down = k_down

        self.__estado = "idle"
        self.__timer_anim = 0
        self.__controles_invertidos = False

    @property
    def piso_actual(self):
        return self.__piso_idx

    @property
    def controles_invertidos(self):
        return self.__controles_invertidos

    @controles_invertidos.setter
    def controles_invertidos(self, valor: bool):
        self.__controles_invertidos = valor

    # Actualizar movimiento y animación
    def update(self):
        if self.__timer_anim > 0:
            self.__timer_anim -= 1
            if self.__timer_anim <= 0:
                self.__estado = "idle"

        # Lógica de controles invertidos
        if self.__controles_invertidos:
            accion_subir = -1
        else:
            accion_subir = 1

        if self.__controles_invertidos:
            accion_bajar = 1
        else:
            accion_bajar = -1

        # Tecla Arriba
        if pyxel.btnp(self.__k_up):
            nuevo_idx = self.__piso_idx + accion_subir
            if 0 <= nuevo_idx < len(self.__pisos):
                self.__piso_idx = nuevo_idx

        # Tecla Abajo
        if pyxel.btnp(self.__k_down):
            nuevo_idx = self.__piso_idx + accion_bajar
            if 0 <= nuevo_idx < len(self.__pisos):
                self.__piso_idx = nuevo_idx

        self.__y = self.__pisos[self.__piso_idx]

    # Iniciar animación levantar
    def levantar_paquete(self):
        self.__estado = "levantando"
        self.__timer_anim = 8

    # Dibujar personaje
    def draw(self, paquete_en_spawn: bool = False):

        if self.__tipo == "mario":
            if self.__estado == "levantando":
                u = 16
            else:
                u = 0
            v = 0
        else:  # Luigi
            v = 16
            if self.__estado == "levantando":
                u = 32
            else:
                if self.__piso_idx == 0 and not paquete_en_spawn:
                    u = 16
                else:
                    u = 0

        pyxel.blt(self.__x, self.__y, 0, u, v, 16, 16, 0)