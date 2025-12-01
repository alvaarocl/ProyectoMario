import pyxel
from game.entidades.cinta import Cinta
from game.entidades.paquete import Paquete
from game.UI.marcador import Marcador

class Juego:
    def __init__(self):
        pyxel.init(512, 256, title="Proyecto Mario")
        pyxel.load("../assets/assets.pyxres")

        # Posicion Mario
        self.mario_x = 145
        self.mario_y = 224
        self.mario_piso = 0

        # Posicion Luigi
        self.luigi_x = 345
        self.luigi_y = 224
        self.luigi_piso = 0

        # Pisos jugables (coordenadas Y donde se paran los personajes)
        self.pisos_mario = [224, 183, 142, 101, 60]
        self.pisos_luigi = [224, 199, 158, 117, 76]


        # Cintas
        self.crear_cintas()

        # Paquetes
        self.paquetes = []     # Lista global de todos los paquetes
        self.fallos = 0        # Contador de fallos
        self.puntos = 0        # Contador de puntos

        #Timer
        self.tiempo_spawn = 120
        self.contador_spawn = 0
        self.siguiente_id_paquete = 2

        # Creamos un paquete de prueba y lo colocamos en la cinta 0
        self.paquete = Paquete(1)

        self.inicializar_paquete_en_cinta0(self.paquete)
        self.paquetes.append(self.paquete)

        #Marcador
        self.marcador = Marcador()
        
        #Jefe
        self.jefe_activo = False
        self.jefe_timer = 0
        self.fallos_para_regaño = 3    # Cada cuántos fallos aparece
        self.jefe_duracion = 60        # Cuánto tiempo se queda (60 frames = 1 segundo)
        
        #Niveles
        self.en_menu = True
        self.nivel_actual = None

    def crear_cintas(self):
        self.cintas = []
        y = 225
        for i in range(9):
            if i == 0:
                x_inicio = 512
                x_fin = 179
                direccion = -1
            elif i % 2 == 0:
                # Cintas pares: derecha → izquierda
                x_inicio = 315
                x_fin = 179
                direccion = -1
            else:
                # Cintas impares: izquierda → derecha
                x_inicio = 171
                x_fin = 320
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
            y -= 20
            
      def seleccionar_nivel(self, nivel):
        self.nivel_actual = nivel
        self.en_menu = False
    
        if nivel == 1:
            self.tiempo_spawn = 90
            velocidad = 1
        elif nivel == 2:
            self.tiempo_spawn = 60
            velocidad = 2
        else:
            self.tiempo_spawn = 40
            velocidad = 3
    
        # Cambiar velocidad de todas las cintas
        for cinta in self.cintas:
            cinta.velocidad = velocidad      
    
    def inicializar_paquete_en_cinta0(self, paquete: Paquete):
        cinta0 = self.cintas[0]
        paquete.cinta_actual = 0
        paquete.piso_paquete = cinta0.piso
        paquete.posicion_paquete_x = cinta0.x_inicio
        paquete.posicion_paquete_y = cinta0.y - 5  # un pelín encima
        paquete.estado = "spawn"
        cinta0.agregar_paquete(paquete)

    def crear_paquete(self):
        nuevo = Paquete(len(self.paquetes)+1)
        self.inicializar_paquete_en_cinta0(nuevo)
        self.paquetes.append(nuevo)

    def update(self):
        #Niveles
        if self.en_menu:
            if pyxel.btnp(pyxel.KEY_1):
                self.seleccionar_nivel(1)
            if pyxel.btnp(pyxel.KEY_2):
                self.seleccionar_nivel(2)
            if pyxel.btnp(pyxel.KEY_3):
                self.seleccionar_nivel(3)
            return
                
        
        # Movimiento Mario
        if pyxel.btnp(pyxel.KEY_W):
            if self.mario_piso < len(self.pisos_mario) - 1:
                self.mario_piso += 1

        if pyxel.btnp(pyxel.KEY_S):
            if self.mario_piso > 0:
                self.mario_piso -= 1

        self.mario_y = self.pisos_mario[self.mario_piso]

        # Movimiento Luigi
        if pyxel.btnp(pyxel.KEY_UP):
            if self.luigi_piso < len(self.pisos_luigi) - 1:
                self.luigi_piso += 1

        if pyxel.btnp(pyxel.KEY_DOWN):
            if self.luigi_piso > 0:
                self.luigi_piso -= 1

        self.luigi_y = self.pisos_luigi[self.luigi_piso]

        #Spawn
        self.contador_spawn += 1
        if self.contador_spawn >= self.tiempo_spawn:
            self.contador_spawn = 0
            self.crear_paquete()

        # Mover paquetes en cada cinta
        for cinta in self.cintas:
            cinta.actualizar_movimiento()

        # Ver si alguno ha llegado al final de su cinta
        self.verificar_paquetes_fin_cinta()

        self.mario_y = self.pisos_mario[self.mario_piso]
        self.luigi_y = self.pisos_luigi[self.luigi_piso]

        # Mover cintas
        for cinta in self.cintas:
            cinta.actualizar_movimiento()

        # Ver si hay que subir o tirar paquetes
        self.verificar_paquetes_fin_cinta()

        # --- FÍSICA DE CAÍDA ---
        for paquete in self.paquetes:
            if paquete.estado == "perdido":
                paquete.posicion_paquete_y += 1  # Velocidad de caída

                if paquete.posicion_paquete_y > 260:
                    paquete.estado = "fuera"
                    
        #Jefe
        if not self.jefe_activo and self.marcador.fallos() >= self.fallos_para_regaño:
            self.jefe_activo = True
            self.jefe_timer = self.jefe_duracion
            
        if self.jefe_activo:
            self.jefe_timer -= 1
    
            # El jefe aparece y NO se mueve nada
            if self.jefe_timer <= 0:
                self.jefe_activo = False
                # Resetea el contador de fallos del jefe (NO afecta al marcador)
                self.fallos_para_regaño += 3   # Cada vez cuesta más que salga el jefe
            return   # IMPORTANTE: frena toda la lógica del juego mientras el jefe está activo

    def draw(self):
        
        if self.en_menu:
            pyxel.cls(0)
            pyxel.text(150, 100, "SELECCIONA NIVEL", 7)
            pyxel.text(150, 120, "1 - FACIL", 11)
            pyxel.text(150, 135, "2 - NORMAL", 10)
            pyxel.text(150, 150, "3 - DIFICIL", 8)
            return
        
        pyxel.cls(6)

        pyxel.bltm(0, 0, 0, 512, 0, 512, 256)

        #Jefe
        pyxel.blt(442, 168, 2, 0, 0, 16, 32, 0)
        pyxel.blt(380, 200, 1, 0, 192, 88, 8, 0)


        # Camion
        pyxel.blt(25, 142, 1, 0, 120, 88, 8, 0)
        pyxel.blt(65, 110, 0, 0, 64, 48, 32, 0)
        pyxel.blt(25, 80, 1, 0, 0, 16, 64, 0)

        # Puerta
        pyxel.blt(5, 218, 2, 0, 0, 16, 32, 0)

        # Paquete
        for paquete in self.paquetes:
            paquete.draw()

        # Salida cajas
        pyxel.blt(383, 228, 1, 0, 168, 80, 16, 0)
        pyxel.blt(432, 228, 1, 0, 168, 80, 16, 0)
        pyxel.blt(480, 224, 1, 16, 0, 32, 32, 0)

        # Caída cajas
        pyxel.blt(155, 240, 2, 16, 48, 32, 16, 6)
        pyxel.blt(310, 240, 2, 16, 48, 32, 16, 6)
        pyxel.blt(360, 240, 2, 16, 48, 32, 16, 6)

        # Escaleras gráficas
        pyxel.blt(88, 240, 2, 0, 48, 16, 16, 6)
        pyxel.blt(102, 229, 2, 16, 48, 32, 16, 6)
        pyxel.blt(56, 240, 2, 16, 48, 32, 16, 6)
        pyxel.blt(24, 240, 2, 16, 48, 32, 16, 6)
        pyxel.blt(0, 240, 2, 16, 48, 32, 16, 6)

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
            y -= 20

            # Escaleras
        y1, y2 = 245, 260
        for i in range(4):
            if i % 2 == 0:
                x1, x2 = 145, 340
                u, v, w, h = 0, 104, 16, 16
                y1 -= 41
                y2 -= 41
            else:
                x1, x2 = 145, 340
                u, v, w, h = 0, 104, 16, 16
                y1 -= 41
                y2 -= 41
            pyxel.blt(x1, y1, 0, u, v, w, h, 0)
            pyxel.blt(x2, y2, 0, u, v, w, h, 0)

        # Plataformas
        y1, y2 = 280, 280
        for i in range(5):
            if i % 2 == 0:
                x1, x2 = 130, 340
                u, v, w, h = 0, 136, 32, 8
                y1 -= 41
                y2 -= 41
            else:
                if i == 1:
                    x1, x2 = 130, 340
                    u, v, w, h = 0, 136, 32, 8
                    y1 -= 41
                    y2 -= 25
                else:
                    x1, x2 = 130, 340
                    u, v, w, h = 0, 136, 32, 8
                    y1 -= 41
                    y2 -= 41
            pyxel.blt(x1, y1, 1, u, v, w, h, 0)
            pyxel.blt(x2, y2, 1, u, v, w, h, 0)


        # Columna central
        for y in [192, 128, 64, 0]:
            pyxel.blt(240, y, 0, 32, 184, 16, 64, 0)

        # Mario
        pyxel.blt(self.mario_x, self.mario_y, 0, 0, 0, 16, 16, 0)
        # Luigi
        pyxel.blt(self.luigi_x, self.luigi_y, 0, 16, 16, 16, 16, 0)

        #Marcador
        self.marcador.dibujar()
        
        #Jefe
        if self.jefe_activo:
            pyxel.blt(442, 168, 2, 0, 32, 16, 32, 0)  # sprite enfadado

    def verificar_paquetes_fin_cinta(self):
        for paquete in self.paquetes:
            if paquete.cinta_actual == 0 and paquete.estado == "fin_spawn":
                if self.luigi_piso == 0:
                    paquete.estado = "moviendo"
                else:
                    self.perder_paquete(paquete)
                continue

            if paquete.estado != "fin_cinta":
                continue

            paquete.piso_paquete = paquete.cinta_actual // 2
            paquete_recogido = False

            if paquete.cinta_actual % 2 == 0:
                if self.mario_piso == paquete.piso_paquete:
                        paquete_recogido = True

            else:
                if self.luigi_piso == paquete.piso_paquete + 1:
                        paquete_recogido = True

            if paquete_recogido:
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
        paquete.posicion_paquete_x = cinta_nueva.x_inicio
        paquete.posicion_paquete_y = cinta_nueva.y - 5

        # 7. Añadir a la nueva cinta
        cinta_nueva.agregar_paquete(paquete)

        # 8. Sumar punto
        self.marcador.sumar_punto()

    def perder_paquete(self, paquete):
        cinta_actual = self.cintas[paquete.cinta_actual]
        if paquete in cinta_actual.paquetes:
            cinta_actual.quitar_paquete(paquete)

        paquete.estado = "perdido"
        self.marcador.sumar_fallo()

    def entregar_a_camion(self, paquete):
        # Eliminar de su cinta actual
        cinta_actual = self.cintas[paquete.cinta_actual]
        if paquete in cinta_actual.paquetes:
            cinta_actual.quitar_paquete(paquete)

        paquete.estado = "entregado"
        self.puntos += 10


