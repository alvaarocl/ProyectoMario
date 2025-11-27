"""
Created by Álvaro Carpintero López nov 2025
Universidad Carlos III de Madrid
"""
import pyxel
from game.entidades.cinta import Cinta
from game.entidades.paquete import Paquete

class Juego:
    def __init__(self):
        pyxel.init(512, 256, title="Proyecto Mario")
        pyxel.load("../assets/assets.pyxres")

        #Posicion mario
        self.mario_x = 110
        self.mario_y = 224
        self.mario_piso = 0
        self.luigi_piso = 0

        #Posicion luigi
        self.luigi_x = 362
        self.luigi_y = 224

        #Pisos
        self.pisos = [224, 194, 164, 134, 104, 74, 44, 14]

        #Cintas
        self.crear_cintas()

        #Paquete
        self.paquete = Paquete(1)
        self.cintas[0].agregar_paquete(self.paquete)

    def crear_cintas(self):
        self.cintas = []
        y = 225
        for i in range(9):
            if i % 2 == 0:
                x_inicio = 253
                x_fin= 179
                direccion = -1
            else:
                x_inicio = 171
                x_fin = 253
                direccion = 1
            cinta = Cinta(id_cinta=i, x_inicio=x_inicio, x_fin=x_fin, y=y,direccion=direccion, piso=i // 2, velocidad=1)
            self.cintas.append(cinta)
            y -= 30



    def update(self):
        if pyxel.btnp(pyxel.KEY_W):
            if self.mario_piso < len(self.pisos)-1:
                self.mario_piso += 1

        if pyxel.btnp(pyxel.KEY_S):
            if self.mario_piso > 0:
                self.mario_piso -= 1

        self.mario_y = self.pisos[self.mario_piso]


        if pyxel.btnp(pyxel.KEY_UP):
            if self.luigi_piso < len(self.pisos)-1:
                self.luigi_piso += 1

        if pyxel.btnp(pyxel.KEY_DOWN):
            if self.luigi_piso > 0:
                self.luigi_piso -= 1

        self.luigi_y = self.pisos[self.luigi_piso]

        for cinta in self.cintas:
            cinta.actualizar_movimiento()

    def draw(self):
        pyxel.cls(6)

        #Mario
        pyxel.blt(self.mario_x, self.mario_y, 0, 0, 0, 16, 16, 0)
        #Luigi
        pyxel.blt(self.luigi_x, self.luigi_y, 0, 16, 16, 16, 16, 0)
        #Camion
        pyxel.blt(20, 52, 1, 0, 128, 48, 8, 0)
        pyxel.blt(20, 20, 0, 0, 64, 48, 32, 0)

        #Puerta
        pyxel.blt(5, 224, 2, 0, 0, 16, 32, 0)
        # Paquete
        self.paquete.draw()
        #Salida cajas
        pyxel.blt(432, 228, 1, 0, 168, 80, 16, 0)
        pyxel.blt(480, 224, 1, 16, 0, 32, 32, 0)
        #Caida cajas
        pyxel.blt(150, 240, 2, 16, 48, 32, 16, 1)
        pyxel.blt(330, 240, 2, 16, 48, 32, 16, 1)
        #Escaleras graficas
        pyxel.blt(64, 240, 2, 0, 48, 16, 16, 1)
        pyxel.blt(80, 229, 2, 16, 48, 32, 16, 1)

        #Cintas
        y = 228
        for i in range(9):
            if i % 2 == 0:
                x1, x2 = 179, 253
                u, v, w ,h = 0, 144, 72, 16
            else:
                x1, x2 = 171, 253
                u, v, w, h = 0, 168, 80, 16
            pyxel.blt(x1, y, 1, u, v, w, h, 0)
            pyxel.blt(x2, y, 1, u, v, w, h, 0)
            y -= 30

        #Plataformas
        y = 240
        for i in range(9):
            if i % 2 == 0:
                x1, x2 = 102, 362
                u, v, w ,h = 0, 128, 48, 8
            else:
                x1, x2 = 114, 354
                u, v, w, h = 0, 136, 32, 8
            pyxel.blt(x1, y, 1, u, v, w, h, 0)
            pyxel.blt(x2, y, 1, u, v, w, h, 0)
            y -= 30

        #Escaleras
        y = 210
        for i in range(9):
            if i % 2 == 0:
                x1, x2 = 102, 362
                u, v, w ,h = 0, 104, 16, 16
            else:
                x1, x2 = 114, 354
                u, v, w, h = 0, 104, 16, 16
            pyxel.blt(x1, y, 0, u, v, w, h, 0)
            pyxel.blt(x2, y, 0, u, v, w, h, 0)
            y -= 30

        #Columna central
        for y in [192, 128, 64, 0]:
            pyxel.blt(240, y, 0, 32, 184, 16, 64, 0)



