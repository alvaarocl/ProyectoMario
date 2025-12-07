import pyxel
from game.config import CONFIG_NIVELES
from game.nivel import Nivel
from game.entidades.personaje import Personaje
from game.entidades.paquete import Paquete
from game.entidades.camion import Camion
from game.entidades.jefe import Jefe
from game.entidades.escenario import Escenario
from game.UI.marcador import Marcador


class Juego:
    def __init__(self):
        pyxel.init(512, 256, title="Proyecto Mario")
        pyxel.load("assets/assets.pyxres")

        self.__estado = "menu"
        self.__nivel_id = 1

        # Atributos privados
        self.__escenario = None
        self.__mario = None
        self.__luigi = None
        self.__camion = None
        self.__jefe = None
        self.__marcador = Marcador()
        self.__cintas = []
        self.__paquetes = []

        self.__spawn_timer = 0
        self.__incremento_paquetes = 0

    # Inicializar con configuraciones
    def iniciar_juego(self, nivel_id: int) -> None:
        self.__nivel_id = nivel_id
        config = CONFIG_NIVELES[nivel_id]

        self.__escenario = Escenario(nivel_id)
        self.__mario = Personaje("mario", 145, config["pisos_mario"],
                                 pyxel.KEY_W, pyxel.KEY_S)
        self.__luigi = Personaje("luigi", 345, config["pisos_luigi"],
                                 pyxel.KEY_UP, pyxel.KEY_DOWN)

        self.__incremento_paquetes = config["incremento_paquetes"]

        # Controles invertidos si es Crazy
        if nivel_id == 4:
            self.__mario.controles_invertidos = True
            self.__luigi.controles_invertidos = True

        self.__camion = Camion(config["cap_camion"])
        self.__jefe = Jefe(config["int_jefe"])
        self.__marcador.reiniciar(config["fallos"])

        nivel_builder = Nivel(nivel_id)
        self.__cintas = nivel_builder.generar_cintas()

        self.__paquetes = []
        self.nuevo_paquete()
        self.__estado = "juego"

    # Generar paquetes
    def nuevo_paquete(self) -> None:
        p = Paquete(len(self.__paquetes) + 1)
        self.__cintas[0].agregar_paquete(p)
        p.estado = "spawn"
        self.__paquetes.append(p)

    # Actualizar pantalla y sprites
    def update(self) -> None:
        if self.__estado == "menu":
            self.update_menu()
            return
        if self.__estado == "gameover":
            if pyxel.btnp(pyxel.KEY_RETURN): exit()
            return

        self.__camion.update()

        # Jefe manda al trabajo
        if self.__camion.acaba_de_llegar:
            self.__jefe.activar("ambos", tipo="vuelta")

        # Pausa por descanso
        if self.__camion.esta_bloqueando_juego:
            return

        # Pausa si el jefe grita (opcional)
        if self.__jefe.activo:
            self.__jefe.update()
            return

        self.__mario.update()
        self.__luigi.update()
        self.__jefe.update()

        for c in self.__cintas: c.update()
        for p in self.__paquetes: p.update()

        self.gestionar_spawn()
        self.gestionar_transferencias()

        if self.__marcador.check_game_over():
            self.__estado = "gameover"

    # Controles del menu
    def update_menu(self) -> None:
        if pyxel.btnp(pyxel.KEY_1): self.iniciar_juego(1)
        if pyxel.btnp(pyxel.KEY_2): self.iniciar_juego(2)
        if pyxel.btnp(pyxel.KEY_3): self.iniciar_juego(3)
        if pyxel.btnp(pyxel.KEY_4): self.iniciar_juego(4)

    # Spawnear cajas
    def gestionar_spawn(self) -> None:
        self.__spawn_timer += 1

        minimo = 1 + (self.__marcador.puntos // self.__incremento_paquetes)

        # Minimo paquetes en juego
        if len(self.__paquetes) < minimo:
            self.nuevo_paquete()
            self.__spawn_timer = 0
            return

        # Tiempo spawn maximo
        tiempo_objetivo = max(60, 242 - (self.__marcador.puntos // 2))
        if self.__spawn_timer >= tiempo_objetivo:
            self.__spawn_timer = 0
            self.nuevo_paquete()

    # Pasar de cinta
    def gestionar_transferencias(self) -> None:
        for p in list(self.__paquetes):
            if p.cinta_actual == 0 and p.estado == "fin_spawn":
                self.procesar_salida_spawn(p)
            elif p.estado == "fin_cinta":
                self.intentar_subir_nivel(p)

    # Logica salida spawn
    def procesar_salida_spawn(self, p: Paquete) -> None:
        if self.__luigi.piso_actual == 0:
            self.__luigi.levantar_paquete()
            p.x = 315
            p.estado = "moviendo"
        else:
            self.fallar_paquete(p)

    # Detectar personajes
    def intentar_subir_nivel(self, p: Paquete) -> None:
        es_mario = (p.cinta_actual % 2 == 0)
        personaje = self.__mario if es_mario else self.__luigi
        offset = 0 if es_mario else 1

        if personaje.piso_actual == p.piso_paquete + offset:
            personaje.levantar_paquete()
            self.mover_paquete_siguiente_cinta(p)
        else:
            self.fallar_paquete(p)

    # Mover a siguiente cinta
    def mover_paquete_siguiente_cinta(self, p: Paquete) -> None:
        self.__cintas[p.cinta_actual].quitar_paquete(p)
        idx_sig = p.cinta_actual + 1

        # Llegada al camion
        if idx_sig >= len(self.__cintas):
            self.entregar_al_camion(p)
        else:
            # Subir cinta
            nueva_cinta = self.__cintas[idx_sig]
            nueva_cinta.agregar_paquete(p)
            p.estado = "moviendo"
            p.x += nueva_cinta.direccion * 2
            self.__marcador.sumar_punto(1)

    # Entrega y limpieza
    def entregar_al_camion(self, p: Paquete) -> None:
        es_el_ultimo = (self.__camion.carga + 1 == self.__camion.capacidad_max)
        aceptado = self.__camion.recibir_paquete()

        if aceptado:
            if es_el_ultimo:
                self.__marcador.sumar_punto(10)

                # 1. Identificamos cuál es la última cinta
                id_ultima_cinta = len(self.__cintas) - 1

                # 2. Limpiamos la lista interna de esa cinta específica
                self.__cintas[id_ultima_cinta].limpiar_paquetes()

                # 3. Mantenemos solo los paquetes que NO estén en la última cinta.
                # Los de las cintas de abajo se quedan en la lista.
                self.__paquetes = [
                    pkg for pkg in self.__paquetes
                    if pkg.cinta_actual != id_ultima_cinta
                ]

                self.__spawn_timer = 0
                return  # Salimos (el juego se pausará en el update por el estado del camión)

            else:
                self.__marcador.sumar_punto(1)

        # Si no era el último, borramos este paquete concreto de la lista global
        if p in self.__paquetes:
            self.__paquetes.remove(p)

    # Fallo y jefe
    def fallar_paquete(self, p: Paquete) -> None:
        self.__cintas[p.cinta_actual].quitar_paquete(p)
        p.estado = "perdido"
        self.__marcador.sumar_fallo()

        if p.cinta_actual == 0:
            lado = "derecha" if p.x > 256 else "izquierda"
        else:
            lado = "derecha" if p.cinta_actual % 2 != 0 else "izquierda"

        self.__jefe.activar(lado, tipo="fallo")

    # Dibujar juego
    def draw(self) -> None:
        if self.__estado == "menu":
            self.draw_menu()
            return
        if self.__estado == "gameover":
            self.draw_gameover()
            return

        pyxel.cls(6)
        pyxel.bltm(0, 0, 0, 0, 0, 512, 256)

        if self.__escenario: self.__escenario.draw_fondo()

        for p in self.__paquetes: p.draw()
        for c in self.__cintas: c.draw()
        self.__camion.draw()

        self.__mario.draw()
        paq_inv = any(p.cinta_actual == 0 and p.estado == "invisible"
                      for p in self.__paquetes)
        self.__luigi.draw(paq_inv)

        if self.__escenario: self.__escenario.draw_frente()
        self.__jefe.draw()
        self.__marcador.dibujar()
        self.draw_info_nivel()

    def draw_menu(self) -> None:
        pyxel.cls(0)
        pyxel.text(220, 60, "PROYECTO MARIO", 7)
        pyxel.text(220, 100, "Pulsa 1 - Nivel FACIL", 11)
        pyxel.text(220, 115, "Pulsa 2 - Nivel MEDIO", 9)
        pyxel.text(220, 130, "Pulsa 3 - Nivel EXTREMO", 8)
        pyxel.text(220, 145, "Pulsa 4 - Nivel CRAZY", pyxel.frame_count % 16)

    def draw_gameover(self) -> None:
        pyxel.cls(0)
        pyxel.text(230, 120, "GAME OVER!", 8)
        pyxel.text(205, 145, "Pulsa ENTER para salir", 7)

    def draw_info_nivel(self) -> None:
        nombres = {
            1: "NIVEL 1 - FACIL", 2: "NIVEL 2 - MEDIO",
            3: "NIVEL 3 - EXTREMO", 4: "NIVEL 4 - CRAZY"
        }
        texto = nombres.get(self.__nivel_id, f"NIVEL {self.__nivel_id}")
        pyxel.rect(438, 8, len(texto) * 4 + 4, 9, 0)
        pyxel.text(440, 10, texto, 7)

# Ejecución

juego = Juego()
pyxel.run(juego.update, juego.draw)