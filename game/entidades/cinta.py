import pyxel
from typing import List
from game.entidades.paquete import Paquete


class Cinta:
    def __init__(self, id_cinta: int, x_inicio: int, x_fin: int, y: int,
                 direccion: int, piso: int, velocidad: float):
        self.__id = id_cinta
        self.__x_inicio = x_inicio
        self.__x_fin = x_fin
        self.__y = y
        self.__direccion = direccion  # 1: Der, -1: Izq
        self.__piso = piso
        self.__velocidad = velocidad
        self.__paquetes: List[Paquete] = []

        # Datos para dibujarlo
        self.__centro = 245
        if id_cinta % 2 == 0:  # Pares
            self.__draw_x1, self.__draw_x2 = 179, 253
            self.__u, self.__v = 0, 144
            self.__w, self.__h = 72, 16
        else:  # Impares
            self.__draw_x1, self.__draw_x2 = 171, 253
            self.__u, self.__v = 0, 168
            self.__w, self.__h = 80, 16

    # --- Propiedades ---
    @property
    def id(self) -> int:
        return self.__id

    @property
    def piso(self) -> int:
        return self.__piso

    @property
    def direccion(self) -> int:
        return self.__direccion

    @property
    def y(self) -> int:
        return self.__y

    @property
    def paquetes(self) -> List[Paquete]:
        return self.__paquetes

    # Metodo para añadir paquete
    def agregar_paquete(self, paquete: Paquete) -> None:
        paquete.cinta_actual = self.__id
        paquete.piso_paquete = self.__piso
        paquete.x = self.__x_inicio
        paquete.y = self.__y - 8
        self.__paquetes.append(paquete)

    # Metodo para quitar paquete
    def quitar_paquete(self, paquete: Paquete) -> None:
        if paquete in self.__paquetes:
            self.__paquetes.remove(paquete)

    # Vaciar cinta (para el reset)
    def limpiar_paquetes(self) -> None:
        self.__paquetes.clear()

    # Actualizar movimiento
    def update(self) -> None:
        for p in self.__paquetes:
            x_ant = p.x
            p.x += self.__velocidad * self.__direccion

            # LÓGICA ESPECIAL CINTA 0 (SPAWN)
            if self.__id == 0:
                if p.estado == "spawn" and p.x <= 383:
                    p.x = 383
                    p.estado = "fin_spawn"
                    continue

            # Animación al cruzar el centro
            cruzando = (
                        x_ant < self.__centro <= p.x) if self.__direccion == 1 else \
                (x_ant > self.__centro >= p.x)

            if cruzando:
                p.girar()

            # Detectar fin de cinta
            fin = (p.x >= self.__x_fin) if self.__direccion == 1 else \
                (p.x <= self.__x_fin)

            if fin:
                p.estado = "fin_cinta"

    # Dibujar tramos
    def draw(self) -> None:
        pyxel.blt(self.__draw_x1, self.__y, 1, self.__u, self.__v, self.__w,
                  self.__h, 0)
        pyxel.blt(self.__draw_x2, self.__y, 1, self.__u, self.__v, self.__w,
                  self.__h, 0)