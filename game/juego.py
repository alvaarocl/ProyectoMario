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

        self.mario_estado = "idle"
        self.mario_timer = 0

        # Posicion Luigi
        self.luigi_x = 345
        self.luigi_y = 224
        self.luigi_piso = 0

        self.luigi_estado = "idle"
        self.luigi_timer = 0

        # Pisos jugables (coordenadas Y donde se paran los personajes)
        self.pisos_mario = [224, 183, 142, 101, 60]
        self.pisos_luigi = [224, 199, 158, 117, 76]

        # Cintas
        self.nivel = 1
        self.crear_cintas()

        # Paquetes
        self.paquetes = []     # Lista global de todos los paquetes

        # Timer spawn paquetes
        self.tiempo_spawn = 242
        self.contador_spawn = 0
        self.siguiente_id_paquete = 2

        # Creamos un paquete de prueba y lo colocamos en la cinta 0
        self.paquete_inicial = Paquete(1)
        self.inicializar_paquete_en_cinta0(self.paquete_inicial)
        self.paquetes.append(self.paquete_inicial)

        # Marcador
        self.marcador = Marcador()

        # Jefe
        self.jefe_activo = False
        self.jefe_timer = 0
        self.fallos_para_jefe = 1      # Cada cuántos fallos aparece
        self.jefe_duracion = 60        # Frames que se queda

        # Niveles / estado general
        self.nivel_seleccionado = None
        self.cintas_activas = len(self.cintas)
        self.incremento_paq = 50
        self.repartos_para_eliminar_fallo = 3

        # "menu" o "juego"
        self.estado = "menu"

        #Camion
        self.carga_camion = 0
        self.carga_max = 8

        self.camion_timer = 0
        self.camion_descanso = False
        self.carga_para_descanso = self.carga_max
        self.descanso_duracion = 120

    # -------------------------------------------------
    #   CONFIGURACIÓN DE CINTAS Y NIVELES
    # -------------------------------------------------

    def crear_cintas(self):
        nivel = self.nivel
        if nivel == 1:
            self.cintas = []
            y = 225
            for i in range(5):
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
                    id_cinta = i,
                    x_inicio = x_inicio,
                    x_fin = x_fin,
                    y = y,
                    direccion = direccion,
                    piso = piso,
                    velocidad = 1
                )
                self.cintas.append(cinta)
                y -= 20

        elif nivel == 2:
            self.cintas = []
            y = 225
            for i in range(7):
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
                    id_cinta = i,
                    x_inicio = x_inicio,
                    x_fin = x_fin,
                    y = y,
                    direccion = direccion,
                    piso = piso,
                    velocidad = 1
                )
                self.cintas.append(cinta)
                y -= 20
        elif nivel == 3:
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
                    id_cinta = i,
                    x_inicio = x_inicio,
                    x_fin = x_fin,
                    y = y,
                    direccion = direccion,
                    piso = piso,
                    velocidad = 1
                )
                self.cintas.append(cinta)
                y -= 20

        elif nivel == 4:
            self.cintas = []
            y = 225
            for i in range(5):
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
                    id_cinta = i,
                    x_inicio = x_inicio,
                    x_fin = x_fin,
                    y = y,
                    direccion = direccion,
                    piso = piso,
                    velocidad = 1
                )
                self.cintas.append(cinta)
                y -= 20
    def seleccionar_nivel(self, nivel):
        self.nivel = nivel
        self.crear_cintas()
        if nivel == 1:  # Fácil
            self.cintas_activas = 6  # 0–5
            for i, cinta in enumerate(self.cintas):
                if i < self.cintas_activas:
                    cinta.velocidad = 1
            self.incremento_paq = 50
            self.repartos_para_eliminar_fallo = 3

        elif nivel == 2:  # Medio
            self.cintas_activas = 8  # 0–7
            for i, cinta in enumerate(self.cintas):
                if i >= self.cintas_activas:
                    continue
                if i == 0:
                    cinta.velocidad = 1
                elif i % 2 == 0:
                    cinta.velocidad = 1
                else:
                    cinta.velocidad = 1.5
            self.incremento_paq = 30
            self.repartos_para_eliminar_fallo = 5

        elif nivel == 3:  # Extremo
            self.cintas_activas = 10  # 0–9
            for i, cinta in enumerate(self.cintas):
                if i == 0:
                    cinta.velocidad = 1
                elif i % 2 == 0:
                    cinta.velocidad = 1.5
                else:
                    cinta.velocidad = 2
            self.incremento_paq = 20
            self.repartos_para_eliminar_fallo = 5

        elif nivel == 4:  # Crazy
            self.cintas_activas = 6  # 0–5
            for i, cinta in enumerate(self.cintas):
                if i < self.cintas_activas:
                    if i == 0:
                        cinta.velocidad = 1
                    else:
                        cinta.velocidad = pyxel.rndi(1, 2)
            self.incremento_paq = 20
            self.repartos_para_eliminar_fallo = None  # No elimina fallos

    def iniciar_juego(self):
        # Estado
        self.estado = "juego"

        # Aplicar parámetros del nivel
        if self.nivel_seleccionado is not None:
            self.seleccionar_nivel(self.nivel_seleccionado)

        # Vaciar paquetes previos
        self.paquetes = []

        # Crear primer paquete
        p = Paquete(1)
        self.inicializar_paquete_en_cinta0(p)
        self.paquetes.append(p)

        # Reiniciar contadores
        self.contador_spawn = 0
        self.siguiente_id_paquete = 2

        # Reset marcador (si quieres empezar de cero cada partida)
        # self.marcador.reiniciar()

    # -------------------------------------------------
    #   PAQUETES
    # -------------------------------------------------
    def inicializar_paquete_en_cinta0(self, paquete: Paquete):
        cinta0 = self.cintas[0]
        paquete.cinta_actual = 0
        paquete.piso_paquete = cinta0.piso
        paquete.posicion_paquete_x = cinta0.x_inicio
        paquete.posicion_paquete_y = cinta0.y - 5  # un pelín encima
        paquete.estado = "spawn"
        cinta0.agregar_paquete(paquete)

    def crear_paquete(self):
        nuevo = Paquete(len(self.paquetes) + 1)
        self.inicializar_paquete_en_cinta0(nuevo)
        self.paquetes.append(nuevo)

    # -------------------------------------------------
    #   UPDATE GENERAL
    # -------------------------------------------------
    def update(self):
        # 1) Si estamos en el menú, solo procesamos menú
        if self.estado == "menu":
            self.update_menu()
            return

        # 2) Si el jefe está activo, solo contamos su tiempo y congelamos el juego
        if self.jefe_activo:
            self.jefe_timer -= 1
            if self.jefe_timer <= 0:
                self.jefe_activo = False
                self.fallos_para_jefe += 1  # Cada vez cuesta más que salga
            return

        # 3) Lógica normal del juego
        nivel = self.nivel
        if nivel == 1 or nivel == 4:
            self.pisos_mario = [224, 183, 142]
            self.pisos_luigi = [224, 199, 158]
        elif nivel == 2:
            self.pisos_mario = [224, 183, 142, 101]
            self.pisos_luigi = [224, 199, 158, 117]
        elif nivel == 3:
            self.pisos_mario = [224, 183, 142, 101, 60]
            self.pisos_luigi = [224, 199, 158, 117, 76]
        # Movimiento
        nivel = self.nivel
        if nivel == 4:
            if pyxel.btnp(pyxel.KEY_S):
                if self.mario_piso < len(self.pisos_mario) - 1:
                    self.mario_piso += 1
            if pyxel.btnp(pyxel.KEY_W):
                if self.mario_piso > 0:
                    self.mario_piso -= 1
            self.mario_y = self.pisos_mario[self.mario_piso]

            # Movimiento Luigi
            if pyxel.btnp(pyxel.KEY_DOWN):
                if self.luigi_piso < len(self.pisos_luigi) - 1:
                    self.luigi_piso += 1
            if pyxel.btnp(pyxel.KEY_UP):
                if self.luigi_piso > 0:
                    self.luigi_piso -= 1
            self.luigi_y = self.pisos_luigi[self.luigi_piso]
        else:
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

        # Spawn periódico de paquetes
        self.contador_spawn += 1
        if self.contador_spawn >= self.tiempo_spawn:
            self.contador_spawn = 0
            self.crear_paquete()

        # ------------------------
        #  LÓGICA DEL CAMIÓN (Modificada)
        # ------------------------
        if self.camion_descanso:
            self.camion_timer += 1
             # FASE 1: Humo (Frames 0 a 60, por ejemplo 2 segundos)
            if self.camion_timer < 60:
                self.camion_humo = True
            else:
                self.camion_humo = False  # Se va el humo
                # FASE 2: El camión se ha ido (invisible) y vuelve al final
            if self.camion_timer >= self.descanso_duracion:
                self.camion_descanso = False
                self.camion_timer = 0
                self.carga_camion = 0  # ¡Vuelve vacío!
                return

            return  # Pausa lógica mientras descansa (opcional)

        # Mover paquetes en cada cinta
        for cinta in self.cintas:
            cinta.actualizar_movimiento()

        # Ver si alguno ha llegado al final de su cinta
        self.verificar_paquetes_fin_cinta()

        # Física de caída
        for paquete in self.paquetes:
            if paquete.estado == "perdido":
                paquete.posicion_paquete_y += 1  # Velocidad de caída
                if paquete.posicion_paquete_y > 260:
                    paquete.estado = "fuera"

        # 4) Comprobar si debe aparecer el jefe
        if not self.jefe_activo and self.marcador.fallos() >= self.fallos_para_jefe:
            self.jefe_activo = True
            self.jefe_timer = self.jefe_duracion

        if self.mario_timer > 0:
            self.mario_timer -= 1
            if self.mario_timer <= 0:
                self.mario_estado = "idle"

        if self.luigi_timer > 0:
            self.luigi_timer -= 1
            if self.luigi_timer <= 0:
                self.luigi_estado = "idle"

    # -------------------------------------------------
    #   UPDATE MENÚ
    # -------------------------------------------------
    def update_menu(self):
        if pyxel.btnp(pyxel.KEY_1):
            self.nivel_seleccionado = 1
            self.iniciar_juego()
        elif pyxel.btnp(pyxel.KEY_2):
            self.nivel_seleccionado = 2
            self.iniciar_juego()
        elif pyxel.btnp(pyxel.KEY_3):
            self.nivel_seleccionado = 3
            self.iniciar_juego()
        elif pyxel.btnp(pyxel.KEY_4):
            self.nivel_seleccionado = 4
            self.iniciar_juego()

    # -------------------------------------------------
    #   DRAW GENERAL
    # -------------------------------------------------
    def draw(self):
        if self.estado == "menu":
            self.draw_menu()
            return

        if self.estado == "juego":
            self.draw_juego()
            return

        if self.estado == "gameover":
            self.draw_gameover()
            return

        if self.estado == "gamewin":
            self.draw_gamewin()
            return

    def draw_gameover(self):
        pyxel.cls(0)
        pyxel.text(230, 60, "GAME OVER!", 7)
        pyxel.text(220, 145, "Pulsa ENTER para salir", 7)
        if pyxel.btnp(pyxel.KEY_RETURN):
            exit()

    def draw_gamewin(self):
        pyxel.cls(0)
        pyxel.text(220, 60, "HAS GANADO!", pyxel.frame_count % 16)
        pyxel.text(220, 145, "Pulsa ENTER para salir", 7)
        if pyxel.btnp(pyxel.KEY_RETURN):
            exit()

    def draw_menu(self):
        pyxel.cls(0)
        pyxel.text(220, 60, "PROYECTO MARIO", 7)
        pyxel.text(220, 100, "Pulsa 1 - Nivel FACIL", 11)
        pyxel.text(220, 115, "Pulsa 2 - Nivel MEDIO", 9)
        pyxel.text(220, 130, "Pulsa 3 - Nivel EXTREMO", 8)
        pyxel.text(220, 145, "Pulsa 4 - Nivel CRAZY", pyxel.frame_count % 16)

    def draw_juego(self):
        pyxel.cls(6)

        pyxel.bltm(0, 0, 0, 512, 0, 512, 256)

        # Jefe (fondo tranquilo)
        pyxel.blt(442, 168, 2, 0, 0, 16, 32, 0)
        pyxel.blt(380, 200, 1, 0, 192, 88, 8, 0)

        # ------------------------
        #  DIBUJO DEL CAMIÓN
        # ------------------------

        if self.camion_descanso:
            # === CASO 1: EL CAMIÓN SE HA IDO ===

            # Solo dibujamos el humo si toca
            if self.camion_humo:
                frame_humo = (pyxel.frame_count // 5) % 3
                # Ajusta estas coordenadas para que el humo salga donde estaba el camión
                pyxel.blt(110, 165, 1, 240, 80, 16, 16, 0)

        else:
            # === CASO 2: EL CAMIÓN ESTÁ AQUÍ ===

            # 1. Dibujamos la base/ruedas
            pyxel.blt(65, 150, 0, 0, 64, 48, 32, 8)

            # 2. Calculamos sprite según la carga
            camion_sprite_x = 48 * self.carga_camion
            camion_sprite_y = 64

            # 3. Dibujamos el cuerpo del camión
            if camion_sprite_x <= 192:
                pyxel.blt(65, 150, 0, camion_sprite_x, camion_sprite_y, 48, 32, 8)
            else:
                # Caso carga máxima / sprite especial
                camion_sprite_x = 48 * self.carga_camion - 240
                camion_sprite_y = 56
                pyxel.blt(65, 142, 1, camion_sprite_x, camion_sprite_y, 48, 40, 8)

                # Si es el sprite especial que necesita el extra
                if camion_sprite_x == 144:
                    pyxel.blt(110, 165, 1, 240, 80, 16, 16, 0)

            # 4. Cualquier otro detalle del camión (puerta, frontal...)
        pyxel.blt(25, 120, 1, 0, 0, 16, 64, 0)
        pyxel.blt(25, 180, 1, 0, 120, 88, 8, 0)

        # Puerta
        pyxel.blt(5, 218, 2, 0, 0, 16, 32, 0)

        # Paquetes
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
        nivel = self.nivel
        if nivel == 1:
            y = 228
            for i in range(5):
                if i % 2 == 0:
                    x1, x2 = 179, 253
                    u, v, w, h = 0, 144, 72, 16
                else:
                    x1, x2 = 171, 253
                    u, v, w, h = 0, 168, 80, 16
                pyxel.blt(x1, y, 1, u, v, w, h, 0)
                pyxel.blt(x2, y, 1, u, v, w, h, 0)
                y -= 20
        elif nivel == 2:
            y = 228
            for i in range(7):
                if i % 2 == 0:
                    x1, x2 = 179, 253
                    u, v, w, h = 0, 144, 72, 16
                else:
                    x1, x2 = 171, 253
                    u, v, w, h = 0, 168, 80, 16
                pyxel.blt(x1, y, 1, u, v, w, h, 0)
                pyxel.blt(x2, y, 1, u, v, w, h, 0)
                y -= 20
        elif nivel == 3:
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
        elif nivel == 4:
            y = 228
            for i in range(5):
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
        if nivel == 1:
            y1, y2 = 245, 260
            for i in range(2):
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
        elif nivel == 2:
            y1, y2 = 245, 260
            for i in range(3):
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
        elif nivel == 3:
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
        elif nivel == 4:
            y1, y2 = 245, 260
            for i in range(2):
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
        if nivel == 1:
            y1, y2 = 280, 280
            for i in range(3):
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
        elif nivel == 2:
            y1, y2 = 280, 280
            for i in range(4):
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
        elif nivel == 3:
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
        elif nivel == 4:
            y1, y2 = 280, 280
            for i in range(3):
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

        # Luigi
        if self.mario_estado == "idle":
            u_mario, v_mario = 0, 0
        else:
            u_mario, v_mario = 16, 0

        pyxel.blt(self.mario_x, self.mario_y, 0, u_mario, v_mario, 16, 16, 0)

        # Mario
        if self.luigi_estado == "idle" and self.luigi_piso == 0 and paquete.estado != "invisible":
            u_luigi, v_luigi = 16, 16
        elif self.luigi_estado == "idle":
            u_luigi, v_luigi = 0, 16
        elif self.luigi_estado == "idle" and self.luigi_piso != 0:
            u_luigi, v_luigi = 0, 16
        else:
            u_luigi, v_luigi = 32, 16

        pyxel.blt(self.luigi_x, self.luigi_y, 0, u_luigi, v_luigi, 16, 16, 0)

        # Marcador
        self.marcador.dibujar()

        # Jefe enfadado encima si está activo
        if self.jefe_activo:
            if self.jefe_lado == "derecha":
                pyxel.blt(425, 185, 0, 16, 32, 16, 16, 0)  # jefe lado izquierdo
            else:
                pyxel.blt(20, 235, 0, 0, 32, 16, 16, 0)  # jefe lado derecho

    #   LÓGICA PAQUETES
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
            recogido_por = None

            if paquete.cinta_actual % 2 == 0:
                if self.mario_piso == paquete.piso_paquete:
                    paquete_recogido = True
                    recogido_por = "mario"
            else:
                if self.luigi_piso == paquete.piso_paquete + 1:
                    paquete_recogido = True
                    recogido_por = "luigi"

            if paquete_recogido:
                if recogido_por == "mario":
                    self.mario_estado = "levantando"
                    self.mario_timer = 8
                elif recogido_por == "luigi":
                    self.luigi_estado = "levantando"
                    self.luigi_timer = 8

                self.subir_paquete(paquete)
            else:
                self.perder_paquete(paquete)

    def subir_paquete(self, paquete):
        # Índice de la siguiente cinta
        siguiente_cinta = paquete.cinta_actual + 1

        # Última cinta realmente disponible y última cinta "activa" del nivel
        ultima_cinta_real = len(self.cintas) - 1
        ultima_cinta_activa = self.cintas_activas - 1 if hasattr(self, "cintas_activas") else ultima_cinta_real

        # Nos quedamos con la más baja, por seguridad
        ultima_cinta = min(ultima_cinta_real, ultima_cinta_activa)

        # ------------------------------------------------
        # 1) SI YA HA PASADO DE LA ÚLTIMA CINTA → CAMIÓN
        # ------------------------------------------------
        if siguiente_cinta > ultima_cinta:
            cinta_actual = self.cintas[paquete.cinta_actual]

            if paquete in cinta_actual.paquetes:
                cinta_actual.quitar_paquete(paquete)

            if paquete in self.paquetes:
                self.paquetes.remove(paquete)

            # Sumar carga al camión
            self.carga_camion = min(self.carga_camion + 1, self.carga_max)
            self.marcador.sumar_punto_camion()

            # Si el camión se llena → modo descanso
            if self.carga_camion >= self.carga_max and not self.camion_descanso:
                self.camion_descanso = True
                self.camion_timer = 0
                self.camion_humo = True

            return

        # ------------------------------------------------
        # 2) SI NO ES LA ÚLTIMA → SUBE A LA SIGUIENTE CINTA
        # ------------------------------------------------
        cinta_actual = self.cintas[paquete.cinta_actual]
        cinta_nueva = self.cintas[siguiente_cinta]

        if paquete in cinta_actual.paquetes:
            cinta_actual.quitar_paquete(paquete)

        paquete.cinta_actual = siguiente_cinta
        paquete.piso_paquete = cinta_nueva.piso
        paquete.estado = "moviendo"
        paquete.posicion_paquete_x = cinta_nueva.x_inicio
        paquete.posicion_paquete_y = cinta_nueva.y - 5

        cinta_nueva.agregar_paquete(paquete)

        # Punto por subir de cinta
        self.marcador.sumar_punto()

        # Condición de victoria (si quieres)
        if self.marcador.puntos() >= 300:
            self.estado = "gamewin"
            return
    def perder_paquete(self, paquete):
        if paquete.cinta_actual % 2 != 0 or paquete.estado == "fin_spawn":
            self.jefe_lado = "derecha"
        else:
            self.jefe_lado = "izquierda"
        cinta_actual = self.cintas[paquete.cinta_actual]
        if paquete in cinta_actual.paquetes:
            cinta_actual.quitar_paquete(paquete)

        paquete.estado = "perdido"
        self.marcador.sumar_fallo()

        if self.marcador.game_over():
            self.estado = "gameover"
            return