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

        self.centro_cinta = {0: 245, 1:245, 2:245, 3:245, 4:245, 5:245, 6:245, 7:245, 8:245}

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
            # X anterior y nueva
            x_antes = paquete.posicion_paquete_x
            nueva_x = x_antes + self.velocidad * self.direccion
            paquete.posicion_paquete_x = nueva_x

            # --------- LÓGICA DE SPAWN / INVISIBLE (solo cinta 0) ---------
            if self.__id_cinta == 0:
                # Entra al tramo invisible
                if paquete.estado == "spawn" and nueva_x <= 383:
                    paquete.estado = "invisible"

                # Llega al final del tramo invisible (salto al grueso)
                if paquete.estado == "invisible" and nueva_x <= 310:
                    paquete.estado = "fin_spawn"

                # Mientras está en el tramo invisible o justo en fin_spawn,
                # NO queremos fin_cinta ni animación de centro
                if paquete.estado in ("invisible", "fin_spawn"):
                    continue

            # --------- ANIMACIÓN AL CRUZAR EL CENTRO ---------
            centro = self.centro_cinta[self.__id_cinta]

            # Si la cinta va hacia la derecha
            if self.__direccion == 1:
                if x_antes < centro <= nueva_x:
                    # Ha cruzado el centro de izquierda a derecha
                    paquete.animacion = (paquete.animacion + 1) % paquete.animacion_max

            # Si la cinta va hacia la izquierda
            else:
                if x_antes > centro >= nueva_x:
                    # Ha cruzado el centro de derecha a izquierda
                    paquete.animacion = (paquete.animacion + 1) % paquete.animacion_max

            # --------- DETECTAR FIN DE CINTA ---------
            if self.__direccion == 1:  # hacia la derecha
                if nueva_x >= self.__x_fin:
                    paquete.estado = "fin_cinta"
            else:  # hacia la izquierda
                if nueva_x <= self.__x_fin:
                    paquete.estado = "fin_cinta"

    def __str__(self):
        cantidad = len(self.__paquetes)
        return f"Cinta {self.__id_cinta}: piso={self.__piso}, vel={self.__velocidad}, paquetes={cantidad}"

