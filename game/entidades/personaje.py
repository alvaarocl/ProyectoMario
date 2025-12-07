import pyxel


class Personaje:
    def __init__(self, tipo: str, x: int, pisos: list, k_up: int, k_down: int):
        self.tipo = tipo
        self.x = x
        self.pisos = pisos
        self.piso_idx = 0
        self.y = self.pisos[0]

        self.k_up = k_up
        self.k_down = k_down

        self.estado = "idle"
        self.timer_anim = 0

        # Controles invertidos para nivel crazy
        self.controles_invertidos = False

    @property
    def piso_actual(self):
        return self.piso_idx

    def update(self):
        if self.timer_anim > 0:
            self.timer_anim -= 1
            if self.timer_anim <= 0:
                self.estado = "idle"

        # LÓGICA DE CONTROLES INVERTIDOS

        # Definir qué significa "subir" y "bajar" según el modo
        accion_subir = -1 if self.controles_invertidos else 1
        accion_bajar = 1 if self.controles_invertidos else -1

        # Tecla ARRIBA
        if pyxel.btnp(self.k_up):
            nuevo_idx = self.piso_idx + accion_subir

            # Límites
            if 0 <= nuevo_idx < len(self.pisos):
                self.piso_idx = nuevo_idx

        # Tecla ABAJO
        if pyxel.btnp(self.k_down):
            nuevo_idx = self.piso_idx + accion_bajar

            # Límites
            if 0 <= nuevo_idx < len(self.pisos):
                self.piso_idx = nuevo_idx

        self.y = self.pisos[self.piso_idx]
    #Metodo para animación
    def levantar_paquete(self):
        self.estado = "levantando"
        self.timer_anim = 8

    #Metodo para dibujar los personajes
    def draw(self, paquete_en_spawn=False):
        u, v = 0, 0
        if self.tipo == "mario":
            u = 16 if self.estado == "levantando" else 0
            v = 0
        else:  # Luigi
            v = 16
            if self.estado == "levantando":
                u = 32
            else:
                if self.piso_idx == 0 and not paquete_en_spawn:
                    u = 16
                else:
                    u = 0
        pyxel.blt(self.x, self.y, 0, u, v, 16, 16, 0)