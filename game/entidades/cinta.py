from game.entidades.paquete import Paquete

class Cinta:
    def __init__(self, id_cinta: int, x_inicio: int, x_fin: int, y: int,
                 direccion: int,
                 piso: int,
                 velocidad: float):

        self.__id_cinta = id_cinta
        self.__x_inicio = x_inicio
        self.__x_fin = x_fin
        self.__y = y
        self.__direccion = direccion
        self.__piso = piso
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
            nueva_x = paquete.posicion_paquete_x + self.__velocidad * self.__direccion

            paquete.posicion_paquete_x = nueva_x

            if self.__direccion == 1:
                if nueva_x >= self.__x_fin:
                    paquete.estado = "fin_cinta"

            elif self.__direccion == -1:
                if nueva_x <= self.__x_inicio:
                    paquete.estado = "fin_cinta"

    def __str__(self):
        cantidad = len(self.__paquetes)
        return f"Cinta {self.__id_cinta}: Vel {self.__velocidad}, Paquetes: {cantidad}"