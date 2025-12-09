import pyxel


class Camion:
    def __init__(self, capacidad_max: int):
        self.__capacidad_max = capacidad_max
        self.__carga = 0
        self.__estado = "activo"  # Estados: "activo", "humo", "fuera"
        self.__timer = 0
        self.__acaba_de_llegar = False

    # --- Propiedades ---
    @property
    def esta_bloqueando_juego(self):
        return self.__estado != "activo"

    @property
    def acaba_de_llegar(self):
        return self.__acaba_de_llegar

    @property
    def carga(self):
        return self.__carga

    @property
    def capacidad_max(self):
        return self.__capacidad_max

    # Metodo para recibir paquetes
    def recibir_paquete(self):
        exito = False

        # Solo procedemos si el estado es activo
        if self.__estado == "activo":
            self.__carga += 1

            # Si llega al tope, iniciamos secuencia de salida
            if self.__carga >= self.__capacidad_max:
                self.__estado = "humo"
                self.__timer = 60
            exito = True
        return exito

    # Actualizar estados
    def update(self):
        self.__acaba_de_llegar = False

        if self.__estado == "activo":
            return

        # Fase Humo
        if self.__estado == "humo":
            self.__timer -= 1
            if self.__timer <= 0:
                self.__estado = "fuera"
                self.__timer = 60

        # Fase Fuera (Descanso)
        elif self.__estado == "fuera":
            self.__timer -= 1
            if self.__timer <= 0:
                self.__estado = "activo"
                self.__carga = 0
                self.__acaba_de_llegar = True

    # Dibujar camión
    def draw(self):
        # Estáticos (siempre visibles)
        pyxel.blt(25, 180, 1, 0, 120, 88, 8, 0)
        pyxel.blt(5, 218, 2, 0, 0, 16, 32, 0)
        pyxel.blt(25, 120, 1, 0, 0, 16, 64, 0)

        if self.__estado == "fuera":
            return

        # Camión base
        pyxel.blt(65, 150, 0, 0, 64, 48, 32, 8)

        # Carga dinámica
        sx_teorico = 48 * self.__carga
        if sx_teorico <= 192:
            pyxel.blt(65, 150, 0, sx_teorico, 64, 48, 32, 8)
        else:
            sx_especial = sx_teorico - 240
            sy_especial = 56
            pyxel.blt(65, 142, 1, sx_especial, sy_especial, 48, 40, 8)
            if sx_especial == 144:
                pyxel.blt(110, 165, 1, 240, 80, 16, 16, 0)

        # Animacion humo
        if self.__estado == "humo":
            pyxel.blt(110, 165, 1, 240, 80, 16, 16, 0)