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

        self.centro_cinta = {0: 220, 1:220, 2:220, 3:220, 4:220, 5:220, 6:220, 7:220, 8:220}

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
    @velocidad.setter
    def velocidad(self, v):
        self.__velocidad = v

    def agregar_paquete(self, paquete: Paquete):
        if isinstance(paquete, Paquete):
            self.__paquetes.append(paquete)

    def quitar_paquete(self, paquete: Paquete):
        if paquete in self.__paquetes:
            self.__paquetes.remove(paquete)

    def actualizar_movimiento(self):
        for paquete in list(self.paquetes):

            # Animación al pasar por centro
            centro = (self.__x_inicio + self.__x_fin) / 2
            if abs(paquete.posicion_paquete_x - centro) < 3:
                paquete.animacion = (paquete.animacion + 1) % paquete.animacion_max

            # Mover en X
            nueva_x = paquete.posicion_paquete_x + self.__velocidad * self.__direccion
            paquete.posicion_paquete_x = nueva_x

            # INVISIBLE SOLO EN CINTA 0
            if self.__id_cinta == 0:
                if paquete.estado == "spawn" and nueva_x <= 383:
                    paquete.estado = "invisible"

            # SI ES INVISIBLE → NO HACER fin_cinta
            if paquete.estado == "invisible" and nueva_x <= 310:
                paquete.estado = "fin_spawn"

            if paquete.estado == "invisible":
                continue

            # FIN DE CINTA
            if self.__direccion == 1:
                if nueva_x >= self.__x_fin:
                    paquete.estado = "fin_cinta"
            else:
                if nueva_x <= self.__x_fin:
                    paquete.estado = "fin_cinta"

    def __str__(self):
        cantidad = len(self.__paquetes)
        return f"Cinta {self.__id_cinta}: piso={self.__piso}, vel={self.__velocidad}, paquetes={cantidad}"

