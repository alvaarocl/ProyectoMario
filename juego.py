import pyxel
from game.config import CONFIG_NIVELES
from game.nivel import Nivel
from game.entidades.personaje import Personaje
from game.entidades.cinta import Cinta
from game.entidades.paquete import Paquete
from game.entidades.camion import Camion
from game.entidades.jefe import Jefe
from game.entidades.escenario import Escenario
from game.UI.marcador import Marcador


class Juego:
    def __init__(self):
        pyxel.init(512, 256, title="Proyecto Mario")
        pyxel.load("assets/assets.pyxres")

        self.estado = "menu"
        self.nivel_id = 1

        self.escenario = None
        self.mario = None
        self.luigi = None
        self.camion = None
        self.jefe = None
        self.marcador = Marcador()
        self.cintas = []
        self.paquetes = []
        self.spawn_timer = 0

    def iniciar_juego(self, nivel_id):
        self.nivel_id = nivel_id
        config = CONFIG_NIVELES[nivel_id]

        self.escenario = Escenario(nivel_id)

        self.mario = Personaje("mario", 145, config["pisos_mario"],
                               pyxel.KEY_W, pyxel.KEY_S)
        self.luigi = Personaje("luigi", 345, config["pisos_luigi"],
                               pyxel.KEY_UP, pyxel.KEY_DOWN)

        self.incremento_paquetes = config["incremento_paquetes"]

        # --- ACTIVAR CONTROLES INVERTIDOS SI ES NIVEL 4 ---
        if nivel_id == 4:
            self.mario.controles_invertidos = True
            self.luigi.controles_invertidos = True

        self.repartos_para_vida = config["repartos_para_vida"]
        self.contador_repartos_completados = 0

        self.camion = Camion(config["cap_camion"])
        self.jefe = Jefe(config["int_jefe"])
        self.marcador.reiniciar(config["fallos"])

        nivel_builder = Nivel(nivel_id)
        self.cintas = nivel_builder.generar_cintas()

        self.paquetes = []
        self.nuevo_paquete()
        self.estado = "juego"

    def nuevo_paquete(self):
        p = Paquete(len(self.paquetes) + 1)
        self.cintas[0].agregar_paquete(p)
        p.estado = "spawn"
        self.paquetes.append(p)

    def update(self):
        if self.estado == "menu":
            self.update_menu()
            return
        if self.estado == "gameover":
            if pyxel.btnp(pyxel.KEY_RETURN): exit()
            return

        # 1. Actualizar Camión
        self.camion.update()

        # -----------------------------------------------------------
        # 2. DETECCIÓN DE VUELTA AL TRABAJO (JEFE EN AMBOS LADOS)
        # -----------------------------------------------------------
        if self.camion.acaba_de_llegar:
            # Activamos al jefe indicando lado "ambos"
            self.jefe.activar("ambos", tipo="vuelta")

        # 3. Pausa por descanso (Si el camión está fuera o con humo)
        if self.camion.esta_bloqueando_juego:
            return

            # 4. Resto del juego (Solo si no hay descanso)
        if self.jefe.activo:
            self.jefe.update()
            return

        self.mario.update()
        self.luigi.update()
        self.jefe.update()

        for c in self.cintas: c.update()
        for p in self.paquetes: p.update()

        self.gestionar_spawn()
        self.gestionar_transferencias()

        if self.marcador.game_over():
            self.estado = "gameover"

    def update_menu(self):
        if pyxel.btnp(pyxel.KEY_1): self.iniciar_juego(1)
        if pyxel.btnp(pyxel.KEY_2): self.iniciar_juego(2)
        if pyxel.btnp(pyxel.KEY_3): self.iniciar_juego(3)
        if pyxel.btnp(pyxel.KEY_4): self.iniciar_juego(4)

    def gestionar_spawn(self):
        self.spawn_timer += 1

        minimo_paquetes = 1 + (self.marcador.puntos // self.incremento_paquetes)

        # REGLA 1: Si estamos por debajo del mínimo exigido, SPAWN INMEDIATO
        if len(self.paquetes) < minimo_paquetes:
            self.nuevo_paquete()
            self.spawn_timer = 0
            return

        # REGLA 2: Dificultad Dinámica
        # Base 242 frames. Restamos tiempo según los puntos.
        # Tope mínimo: 60 frames (para que no sea imposible).
        tiempo_objetivo = max(60, 242 - (self.marcador.puntos // 2))

        if self.spawn_timer >= tiempo_objetivo:
            self.spawn_timer = 0
            self.nuevo_paquete()

    # --- AQUÍ ESTÁN LOS CAMBIOS PRINCIPALES ---
    def gestionar_transferencias(self):
        # Usamos list() para evitar errores al modificar la lista
        for p in list(self.paquetes):

            # 1. SALIDA DEL SPAWN (Cinta 0)
            if p.cinta_actual == 0 and p.estado == "fin_spawn":

                # Comprobamos si Luigi está en el sitio (Piso 0)
                if self.luigi.piso_actual == 0:

                    # --- CORRECCIÓN: SALTO DENTRO DE LA MISMA CINTA 0 ---

                    # 1. Animación personaje
                    self.luigi.levantar_paquete()

                    # 2. Teletransporte (Salto)
                    # No cambiamos p.cinta_actual (sigue siendo la 0)
                    # Simplemente la movemos a la coordenada donde empieza lo "visible"
                    p.x = 315

                    # 3. Cambiar estado para que empiece a moverse normal
                    p.estado = "moviendo"

                    # Nota: No hace falta ajustar Y porque sigue en la misma cinta

                else:
                    # Si Luigi no está, se cae por el hueco (383)
                    self.fallar_paquete(p)

            # 2. FIN DE CINTA NORMAL (Cuando llega al final de cualquier cinta, incluida la 0)
            elif p.estado == "fin_cinta":
                self.intentar_subir_nivel(p)

    def intentar_subir_nivel(self, p):
        es_mario = (p.cinta_actual % 2 == 0)
        personaje = self.mario if es_mario else self.luigi
        offset = 0 if es_mario else 1

        if personaje.piso_actual == p.piso_paquete + offset:
            # ANIMACIÓN ESTÁNDAR AL SUBIR DE NIVEL
            personaje.levantar_paquete()
            self.mover_paquete_siguiente_cinta(p)
        else:
            self.fallar_paquete(p)

    def mover_paquete_siguiente_cinta(self, p):
        self.cintas[p.cinta_actual].quitar_paquete(p)
        idx_sig = p.cinta_actual + 1

        # --- LLEGA AL CAMIÓN ---
        if idx_sig >= len(self.cintas):

            es_el_ultimo = (self.camion.carga + 1 == self.camion.capacidad_max)
            aceptado = self.camion.recibir_paquete()

            if aceptado:
                if es_el_ultimo:
                    self.marcador.sumar_punto(10)

                    # =================================================
                    #  LIMPIEZA TOTAL: SE VACÍA EL JUEGO PARA EL DESCANSO
                    # =================================================
                    # 1. Borramos todos los paquetes de la lista global
                    self.paquetes.clear()

                    # 2. Borramos los paquetes de dentro de cada cinta
                    for c in self.cintas:
                        c.paquetes.clear()

                    # 3. Reiniciamos el timer de spawn para que no salga uno inmediato
                    self.spawn_timer = 0

                    # Nota: Al hacer .clear(), el paquete 'p' actual también desaparece,
                    # así que no hace falta hacer remove(p) después.
                    return
                    # =================================================

                else:
                    self.marcador.sumar_punto(1)

            # Si NO era el último, borramos solo este paquete individual
            if p in self.paquetes:
                self.paquetes.remove(p)

        # --- SUBE A SIGUIENTE CINTA ---
        else:
            nueva_cinta = self.cintas[idx_sig]
            nueva_cinta.agregar_paquete(p)
            p.estado = "moviendo"
            p.x += nueva_cinta.direccion * 2
            self.marcador.sumar_punto(1)

    def fallar_paquete(self, p):
        self.cintas[p.cinta_actual].quitar_paquete(p)
        p.estado = "perdido"
        self.marcador.sumar_fallo()

        # --- LÓGICA CORREGIDA PARA EL LADO DEL JEFE ---

        # CASO ESPECIAL CINTA 0 (Tiene dos agujeros)
        if p.cinta_actual == 0:
            # Si la caja está en la mitad derecha (Spawn), el jefe sale a la derecha.
            # Si la caja llegó al final izquierdo (Luigi), el jefe sale a la izquierda.
            if p.x > 256:
                lado = "derecha"
            else:
                lado = "izquierda"

        # RESTO DE CINTAS (Solo tienen un final)
        else:
            # Cintas Impares (1, 3...) acaban a la Derecha -> Jefe Derecha
            # Cintas Pares (2, 4...) acaban a la Izquierda -> Jefe Izquierda
            if p.cinta_actual % 2 != 0:
                lado = "derecha"
            else:
                lado = "izquierda"

        self.jefe.activar(lado, tipo="fallo")

    def draw(self):
            # 1. MENÚ
            if self.estado == "menu":
                pyxel.cls(0)
                pyxel.text(220, 60, "PROYECTO MARIO", 7)
                pyxel.text(220, 100, "Pulsa 1 - Nivel FACIL", 11)
                pyxel.text(220, 115, "Pulsa 2 - Nivel MEDIO", 9)
                pyxel.text(220, 130, "Pulsa 3 - Nivel EXTREMO", 8)
                pyxel.text(220, 145, "Pulsa 4 - Nivel CRAZY", pyxel.frame_count % 16)
                return

            # 2. GAME OVER
            if self.estado == "gameover":
                pyxel.cls(0)
                pyxel.text(230, 120, "GAME OVER!", 8)
                pyxel.text(205, 145, "Pulsa ENTER para salir", 7)
                return

            # 3. JUEGO ACTIVO
            pyxel.cls(6)
            pyxel.bltm(0, 0, 0, 512, 0, 512, 256)

            # --- CAPAS DEL JUEGO ---
            if self.escenario: self.escenario.draw_fondo()

            # Paquetes, Cintas y Camión
            for p in self.paquetes: p.draw()
            for c in self.cintas: c.draw()
            self.camion.draw()

            # Personajes
            self.mario.draw()
            paq_inv = any(
                p.cinta_actual == 0 and p.estado == "invisible" for p in
                self.paquetes)
            self.luigi.draw(paq_inv)

            # Frente
            if self.escenario: self.escenario.draw_frente()

            # --- UI (INTERFAZ DE USUARIO) ---
            self.jefe.draw()
            self.marcador.dibujar()

            # ==================================================
            #  NUEVO: INDICADOR DE NIVEL (Esquina superior izq)
            # ==================================================
            nombres_niveles = {
                1: "NIVEL 1 - FACIL",
                2: "NIVEL 2 - MEDIO",
                3: "NIVEL 3 - EXTREMO",
                4: "NIVEL 4 - CRAZY"
            }

            # Obtenemos el nombre (o "Desconocido" si fallara algo)
            texto_nivel = nombres_niveles.get(self.nivel_id,
                                              f"NIVEL {self.nivel_id}")

            # Dibujamos un pequeño rectángulo negro detrás para que se lea bien
            pyxel.rect(438, 8, len(texto_nivel) * 4 + 4, 9, 0)

            # Dibujamos el texto en blanco (7) o amarillo (10)
            pyxel.text(440, 10, texto_nivel, 7)

# Ejecución
juego = Juego()
pyxel.run(juego.update, juego.draw)