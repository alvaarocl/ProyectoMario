from game.entidades.paquete import Paquete

class Cinta:
    def __init__(self, id_cinta: int, x_inicio: int, x_fin: int, y: int,
                 direccion: int,
                 piso: int,
                 velocidad: float):

        self.__id_cinta = id_cinta
        self.__x_inicio = x_inicio
        self.__x_fin = x_fin     # OJO: SIEMPRE el extremo FINAL de la cinta
        self.__y = y
        self.__direccion = direccion   # +1: izq→der, -1: der→izq
        self.__piso = piso             # piso lógico (0,1,2...) donde está esta cinta
        self.__velocidad = velocidad
        self.__paquetes = []

    @property
    def id(self):
        return self.__id_cinta

    @property
    def x_inicio(self):
        return self.__x_inicio

    @property
    def x_fin(self):
        return self.__x_fin

    @property
    def y(self):
        return self.__y

    @property
    def direccion(self):
        return self.__direccion

    @property
    def piso(self):
        return self.__piso

    @property
    def velocidad(self):
        return self.__velocidad

    @property
    def paquetes(self):
        return self.__paquetes

    def agregar_paquete(self, paquete: Paquete):
        if isinstance(paquete, Paquete):
            self.__paquetes.append(paquete)

    def quitar_paquete(self, paquete: Paquete):
        if paquete in self.__paquetes:
            self.__paquetes.remove(paquete)

    def actualizar_movimiento(self):
        for paquete in self.__paquetes:
            if self.__id_cinta == 0:
                if paquete.posicion_paquete_x >= 383:
                    paquete.estado = "spawn"
                    paquete.posicion_paquete_x += self.__velocidad * self.__direccion
                    continue
                if paquete.estado == "spawn" and paquete.posicion_paquete_x < 383:
                    paquete.estado = "moviendo"

            if paquete.estado == "perdido":
                paquete.posicion_paquete_y += paquete.vel_caida

                if paquete.posicion_paquete_y > 256:
                    paquete.estado = "fuera"
                continue

            nueva_x = paquete.posicion_paquete_x + self.__velocidad * self.__direccion
            paquete.posicion_paquete_x = nueva_x

            if self.__direccion == 1:
                if nueva_x >= self.__x_fin:
                    paquete.estado = "fin_cinta"
            else:
                if nueva_x <= self.__x_fin:
                    paquete.estado = "fin_cinta"


    def __str__(self):
        cantidad = len(self.__paquetes)
        return f"Cinta {self.__id_cinta}: piso={self.__piso}, vel={self.__velocidad}, paquetes={cantidad}"
