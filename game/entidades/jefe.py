import pyxel


class Jefe:
    def __init__(self, intervalo_reparacion):
        self.intervalo = intervalo_reparacion
        self.activo = False
        self.timer = 0
        self.duracion = 60
        self.lado = "izquierda"
        self.tipo_enfado = "fallo"
    #Metodo para la aparición del jefe
    def activar(self, lado, tipo="fallo"):
        self.activo = True
        self.timer = self.duracion
        self.lado = lado
        self.tipo_enfado = tipo

    def update(self):
        if self.activo:
            self.timer -= 1
            if self.timer <= 0:
                self.activo = False

    #Dibuja al jefe
    def draw(self):
        # El fondo
        pyxel.blt(442, 168, 2, 0, 0, 16, 32, 0)
        pyxel.blt(380, 200, 1, 0, 192, 88, 8, 0)

        # SI EL JEFE ESTÁ ACTIVO
        if self.activo:

            #1. CÁLCULO DE ANIMACIÓN (Igual para todos los casos)
            anim_frame = (pyxel.frame_count // 5) % 2

            #2. PREPARAMOS LAS COORDENADAS PARA AMBOS LADOS

            #Lado Izquierdo
            if anim_frame == 0:
                u_izq, v_izq = 32, 32
            else:
                u_izq, v_izq = 0, 32

            #Lado Derecho
            if anim_frame == 0:
                u_der, v_der = 48, 32
            else:
                u_der, v_der = 16, 32

            # 3. DIBUJAR SEGÚN EL LADO ACTIVO

            if self.lado == "izquierda":
                pyxel.blt(20, 235, 0, u_izq, v_izq, 16, 16, 0)

            elif self.lado == "derecha":
                pyxel.blt(425, 185, 0, u_der, v_der, 16, 16, 0)

            elif self.lado == "ambos":
                pyxel.blt(20, 235, 0, u_izq, v_izq, 16, 16, 0)  # Izq
                pyxel.blt(425, 185, 0, u_der, v_der, 16, 16, 0)  # Dcha