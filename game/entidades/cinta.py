import pyxel

class Cinta:
    def __init__(self, id_cinta, x_inicio, x_fin, y, direccion, piso,
                 velocidad):
        self.id = id_cinta
        self.x_inicio = x_inicio
        self.x_fin = x_fin
        self.y = y
        self.direccion = direccion  # 1: Der, -1: Izq
        self.piso = piso
        self.velocidad = velocidad
        self.paquetes = []

        # Datos para dibujado (optimización: calcular solo una vez al inicio)
        self.centro = 245
        if id_cinta % 2 == 0:  # Pares
            self.draw_x1, self.draw_x2 = 179, 253
            self.u, self.v = 0, 144
            self.w, self.h = 72, 16
        else:  # Impares
            self.draw_x1, self.draw_x2 = 171, 253
            self.u, self.v = 0, 168
            self.w, self.h = 80, 16

    def agregar_paquete(self, paquete):
        # Al añadir, reseteamos posición y estado básico
        paquete.cinta_actual = self.id
        paquete.piso_paquete = self.piso
        paquete.x = self.x_inicio
        paquete.y = self.y - 8
        self.paquetes.append(paquete)

    def quitar_paquete(self, paquete):
        if paquete in self.paquetes:
            self.paquetes.remove(paquete)

    def update(self):
        for p in self.paquetes:
            x_ant = p.x
            p.x += self.velocidad * self.direccion

            # --- LÓGICA ESPECIAL CINTA 0 (SPAWN) MODIFICADA ---
            if self.id == 0:
                # Si llega a la coordenada 383 (o menos, porque va hacia la izquierda)
                # y todavía está en estado 'spawn', detenemos ahí el paquete.
                if p.estado == "spawn" and p.x <= 383:
                    p.x = 383  # Lo clavamos visualmente en el borde
                    p.estado = "fin_spawn"  # Marcamos que está listo para el salto
                    continue  # Dejamos de actualizarlo este frame

            # --- FIN LÓGICA ESPECIAL ---

            # Animación de giro al cruzar el centro
            cruzando = (
                        x_ant < self.centro <= p.x) if self.direccion == 1 else (
                        x_ant > self.centro >= p.x)
            if cruzando:
                p.girar()

            # Detectar fin de cinta (Para todas las cintas, incluida la 0 si se nos pasara algo)
            fin = (p.x >= self.x_fin) if self.direccion == 1 else (
                        p.x <= self.x_fin)
            if fin:
                p.estado = "fin_cinta"

    def draw(self):
        # Dibuja los dos tramos de la cinta
        # Ajustamos Y ligeramente si es necesario según tus assets originales
        pyxel.blt(self.draw_x1, self.y, 1, self.u, self.v, self.w, self.h, 0)
        pyxel.blt(self.draw_x2, self.y, 1, self.u, self.v, self.w, self.h, 0)

