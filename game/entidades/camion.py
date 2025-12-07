import pyxel

class Camion:
    def __init__(self, capacidad_max):
        self.capacidad_max = capacidad_max
        self.carga = 0
        self.estado = "activo"          # Estados: "activo", "humo", "fuera"
        self.timer = 0
        self.acaba_de_llegar = False

    @property
    def esta_bloqueando_juego(self):        #Metodo para parar el juego
        return self.estado != "activo"

    def recibir_paquete(self):              #Metodo para la entrega de paquetes
        if self.estado != "activo": return False
        self.carga += 1
        if self.carga >= self.capacidad_max:       #Condicional para que salga la animacion de que el camion sale a reparto
            self.estado = "humo"
            self.timer = 60
        return True

    def update(self):
        self.acaba_de_llegar = False

        if self.estado == "activo":
            return

        if self.estado == "humo":
            self.timer -= 1
            if self.timer <= 0:
                self.estado = "fuera"
                self.timer = 60

        elif self.estado == "fuera":
            self.timer -= 1
            if self.timer <= 0:
                self.estado = "activo"
                self.carga = 0
                self.acaba_de_llegar = True

    def draw(self):
        # Estáticos, sprites que no cambian(suelo, pared)
        pyxel.blt(25, 180, 1, 0, 120, 88, 8, 0)
        pyxel.blt(5, 218, 2, 0, 0, 16, 32, 0)

        if self.estado == "fuera": return

        # Dinámicos, el sprite del camion se modifica con la carga
        pyxel.blt(65, 150, 0, 0, 64, 48, 32, 8)

        # Carga
        sx_teorico = 48 * self.carga
        if sx_teorico <= 192:
            pyxel.blt(65, 150, 0, sx_teorico, 64, 48, 32, 8)
        else:
            sx_especial = sx_teorico - 240
            sy_especial = 56
            pyxel.blt(65, 142, 1, sx_especial, sy_especial, 48, 40, 8)
            if sx_especial == 144:
                pyxel.blt(110, 165, 1, 240, 80, 16, 16, 0)

        pyxel.blt(25, 120, 1, 0, 0, 16, 64, 0)

        #Animacion del humo
        if self.estado == "humo":
            pyxel.blt(110, 165, 1, 240, 80, 16, 16, 0)