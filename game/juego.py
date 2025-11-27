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

        # Posicion Mario
        self.mario_x = 110
        self.mario_y = 224
        self.mario_piso = 0

        # Posicion Luigi
        self.luigi_x = 362
        self.luigi_y = 224
        self.luigi_piso = 0

        # Pisos jugables (coordenadas Y donde se paran los personajes)
        self.pisos = [224, 194, 164, 134, 104, 74, 44, 14]

        # Cintas
        self.crear_cintas()

        # Paquetes
        self.paquetes = []     # Lista global de todos los paquetes
        self.fallos = 0        # Contador de fallos
        self.puntos = 0        # Contador de puntos

        # Creamos un paquete de prueba y lo colocamos en la cinta 0
        self.paquete = Paquete(1)
        self.inicializar_paquete_en_cinta0(self.paquete)
        self.paquetes.append(self.paquete)

    def crear_cintas(self):
        self.cintas = []
        y = 225
        for i in range(9):
            if i % 2 == 0:
                # Cintas pares: derecha → izquierda
                x_inicio = 253
                x_fin = 179
                direccion = -1
            else:
                # Cintas impares: izquierda → derecha
                x_inicio = 171
                x_fin = 253
                direccion = 1

            # piso lógico: dos cintas por piso (0,0,1,1,2,2,...)
            piso = i // 2

            cinta = Cinta(
                id_cinta=i,
                x_inicio=x_inicio,
                x_fin=x_fin,
                y=y,
                direccion=direccion,
                piso=piso,
                velocidad=1
            )
            self.cintas.append(cinta)
            y -= 30

    def inicializar_paquete_en_cinta0(self, paquete: Paquete):
        cinta0 = self.cintas[0]
        paquete.cinta_actual = 0
        paquete.piso_paquete = cinta0.piso
        paquete.posicion_paquete_x = cinta0.x_inicio
        paquete.posicion_paquete_y = cinta0.y - 5  # un pelín encima
        paquete.estado = "moviendo"
        cinta0.agregar_paquete(paquete)

    def update(self):
        # Movimiento Mario
        if pyxel.btnp(pyxel.KEY_W):
            if self.mario_piso < len(self.pisos) - 1:
                self.mario_piso += 1

        if pyxel.btnp(pyxel.KEY_S):
            if self.mario_piso > 0:
                self.mario_piso -= 1

        self.mario_y = self.pisos[self.mario_piso]

        # Movimiento Luigi
        if pyxel.btnp(pyxel.KEY_UP):
            if self.luigi_piso < len(self.pisos) - 1:
                self.luigi_piso += 1

        if pyxel.btnp(pyxel.KEY_DOWN):
            if self.luigi_piso > 0:
                self.luigi_piso -= 1

        self.luigi_y = self.pisos[self.luigi_piso]

        # Mover paquetes en cada cinta
        for cinta in self.cintas:
            cinta.actualizar_movimiento()

        # Ver si alguno ha llegado al final de su cinta
        self.verificar_paquetes_fin_cinta()

    def draw(self):
        pyxel.cls(6)

        # Mario
        pyxel.blt(self.mario_x, self.mario_y, 0, 0, 0, 16, 16, 0)
        # Luigi
        pyxel.blt(self.luigi_x, self.luigi_y, 0, 16, 16, 16, 16, 0)
        # Camion
        pyxel.blt(20, 52, 1, 0, 128, 48, 8, 0)
        pyxel.blt(20, 20, 0, 0, 64, 48, 32, 0)

        # Puerta
        pyxel.blt(5, 224, 2, 0, 0, 16, 32, 0)
        # Paquete
        self.paquete.draw()
        # Salida cajas
        pyxel.blt(432, 228, 1, 0, 168, 80, 16, 0)
        pyxel.blt(480, 224, 1, 16, 0, 32, 32, 0)
        # Caída cajas
        pyxel.blt(150, 240, 2, 16, 48, 32, 16, 1)
        pyxel.blt(330, 240, 2, 16, 48, 32, 16, 1)
        # Escaleras gráficas
        pyxel.blt(64, 240, 2, 0, 48, 16, 16, 1)
        pyxel.blt(80, 229, 2, 16, 48, 32, 16, 1)

        # Cintas (solo dibujo, sin lógica)
        y = 228
        for i in range(9):
            if i % 2 == 0:
                x1, x2 = 179, 253
                u, v, w, h = 0, 144, 72, 16
            else:
                x1, x2 = 171, 253
                u, v, w, h = 0, 168, 80, 16
            pyxel.blt(x1, y, 1, u, v, w, h, 0)
            pyxel.blt(x2, y, 1, u, v, w, h, 0)
            y -= 30

        # Plataformas
        y = 240
        for i in range(9):
            if i % 2 == 0:
                x1, x2 = 114, 354
                u, v, w, h = 0, 136, 32, 8
            else:
                x1, x2 = 102, 362
                u, v, w, h = 0, 128, 48, 8
            pyxel.blt(x1, y, 1, u, v, w, h, 0)
            pyxel.blt(x2, y, 1, u, v, w, h, 0)
            y -= 30

        # Escaleras
        y = 210
        for i in range(9):
            if i % 2 == 0:
                x1, x2 = 102, 362
                u, v, w, h = 0, 104, 16, 16
            else:
                x1, x2 = 114, 354
                u, v, w, h = 0, 104, 16, 16
            pyxel.blt(x1, y, 0, u, v, w, h, 0)
            pyxel.blt(x2, y, 0, u, v, w, h, 0)
            y -= 30

        # Columna central
        for y in [192, 128, 64, 0]:
            pyxel.blt(240, y, 0, 32, 184, 16, 64, 0)

    def verificar_paquetes_fin_cinta(self):
        for paquete in self.paquetes:

            if paquete.estado != "fin_cinta":
                continue  # si no está EXACTAMENTE al final, no hacemos nada

            cinta = self.cintas[paquete.cinta_actual]
            piso = cinta.piso  # piso lógico de esa cinta

            # ¿Qué personaje debe recogerlo?
            if piso % 2 == 0:
                responsable = "mario"
                esta_en_puesto = (self.mario_piso == piso)
            else:
                responsable = "luigi"
                esta_en_puesto = (self.luigi_piso == piso)

            if esta_en_puesto:
                self.subir_paquete(paquete)
            else:
                self.perder_paquete(paquete)

    def subir_paquete(self, paquete):

        # 1. Calcular siguiente cinta
        siguiente_cinta = paquete.cinta_actual + 1

        # 2. Si ya está en la última cinta → entregar al camión
        if siguiente_cinta >= len(self.cintas):
            self.entregar_a_camion(paquete)
            return

        # 3. Obtener cinta actual y siguiente
        cinta_actual = self.cintas[paquete.cinta_actual]
        cinta_nueva = self.cintas[siguiente_cinta]

        # 4. Quitar de la cinta actual
        if paquete in cinta_actual.paquetes:
            cinta_actual.quitar_paquete(paquete)

        # 5. Actualizar datos del paquete
        paquete.cinta_actual = siguiente_cinta
        paquete.piso_paquete = cinta_nueva.piso
        paquete.estado = "moviendo"

        # 6. Reposicionar en la nueva cinta
        if cinta_nueva.direccion == 1:  # izquierda → derecha
            paquete.posicion_paquete_x = cinta_nueva.x_inicio
        else:                           # derecha → izquierda
            paquete.posicion_paquete_x = cinta_nueva.x_fin

        paquete.posicion_paquete_y = cinta_nueva.y - 5

        # 7. Añadir a la nueva cinta
        cinta_nueva.agregar_paquete(paquete)

        # 8. Sumar punto
        self.puntos += 1

    def perder_paquete(self, paquete):
        # De momento solo lo marcamos como perdido y sumamos fallo
        paquete.estado = "perdido"
        self.fallos += 1
        # Aquí podrías reiniciar el paquete o eliminarlo, según tu diseño

    def entregar_a_camion(self, paquete):
        # Eliminar de su cinta actual
        cinta_actual = self.cintas[paquete.cinta_actual]
        if paquete in cinta_actual.paquetes:
            cinta_actual.quitar_paquete(paquete)

        paquete.estado = "entregado"
        self.puntos += 10
