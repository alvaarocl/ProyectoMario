import pyxel


class Camion:
    def __init__(self, capacidad_max):
        self.capacidad_max = capacidad_max
        self.carga = 0

        # Estados: "activo", "humo", "fuera"
        self.estado = "activo"
        self.timer = 0

    @property
    def esta_bloqueando_juego(self):
        # Si NO está activo (está echando humo o se ha ido), bloquea el juego
        return self.estado != "activo"

    def recibir_paquete(self):
        if self.estado != "activo": return False

        self.carga += 1

        # Si llega al tope, iniciamos la secuencia
        if self.carga >= self.capacidad_max:
            self.estado = "humo"  # Fase 1: Humo
            self.timer = 60  # 2 segundos de humo

        return True

    def update(self):
        # Si está activo, no hace nada especial
        if self.estado == "activo":
            return

        # FASE 1: HUMO (El juego estará pausado visualmente)
        if self.estado == "humo":
            self.timer -= 1
            if self.timer <= 0:
                self.estado = "fuera"  # Fase 2: Desaparece
                self.timer = 60  # 2 segundos fuera

        # FASE 2: FUERA (Descanso total)
        elif self.estado == "fuera":
            self.timer -= 1
            if self.timer <= 0:
                # Vuelve vacío y reactiva el juego
                self.estado = "activo"
                self.carga = 0

    def draw(self):
        # ============================================================
        # 1. ELEMENTOS ESTÁTICOS (SIEMPRE VISIBLES)
        # ============================================================
        # Estos se dibujan SIEMPRE, incluso si el camión se ha ido "fuera".
        # Son la plataforma del suelo y la estructura de la puerta del garaje.
        pyxel.blt(25, 120, 1, 0, 0, 16, 64, 0)

        # Suelo bajo la cabina/ruedas
        pyxel.blt(25, 180, 1, 0, 120, 88, 8, 0)
        # Estructura frontal / puerta garaje
        pyxel.blt(5, 218, 2, 0, 0, 16, 32, 0)

        # ============================================================
        # 2. CONDICIÓN DE SALIDA
        # ============================================================
        # Si el camión se ha ido físicamente, dejamos de dibujar aquí.
        if self.estado == "fuera":
            return

        # ============================================================
        # 3. ELEMENTOS DINÁMICOS (EL CAMIÓN)
        # ============================================================
        # Solo se dibujan si el estado es "activo" o "humo".

        # Base / Ruedas
        pyxel.blt(65, 150, 0, 0, 64, 48, 32, 8)

        # --- LÓGICA DE CARGA COMPLEJA (CORREGIDA) ---
        # Calculamos la X teórica basada en 48 pixeles por caja
        sx_teorico = 48 * self.carga

        # Usamos el límite de 192 (4 cajas) para saber si cambiamos de fila de sprites
        if sx_teorico <= 192:
            # Sprites normales (fila Y=64)
            pyxel.blt(65, 150, 0, sx_teorico, 64, 48, 32, 8)
        else:
            # Sprites de carga alta (fila Y=56, según tu código original)
            # Ajustamos la X restando lo de la primera fila
            sx_especial = sx_teorico - 240
            sy_especial = 56

            # Dibujamos el sprite especial
            # NOTA: Asegúrate que 'sx_especial' no se salga de tu imagen si tienes muchas cajas
            pyxel.blt(65, 142, 1, sx_especial, sy_especial, 48, 40, 8)

            # El parche gráfico extra que tenías para un caso concreto
            if sx_especial == 144:
                pyxel.blt(110, 165, 1, 240, 80, 16, 16, 0)

        # --- HUMO (Solo si corresponde) ---
        if self.estado == "humo":
            # Puedes añadir animación aquí con frame_count si quieres
            pyxel.blt(110, 165, 1, 240, 80, 16, 16, 0)