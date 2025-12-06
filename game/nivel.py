import random
from game.entidades.cinta import Cinta
from game.config import CONFIG_NIVELES


class Nivel:
    def __init__(self, dificultad):
        self.config = CONFIG_NIVELES[dificultad]

    def generar_cintas(self):
        cintas = []
        y = 225
        num = self.config["cintas"]

        # Leemos configuración
        v_par = self.config["vel_pares"]
        v_impar = self.config["vel_impares"]

        for i in range(num):
            # 1. Configurar Posición y Dirección
            if i == 0:
                xi, xf, dire = 512, 179, -1
            elif i % 2 == 0:
                xi, xf, dire = 315, 179, -1
            else:
                xi, xf, dire = 171, 320, 1

            # 2. Configurar Velocidad (LÓGICA ACTUALIZADA)

            # --- MODO CRAZY (Si las velocidades son -1) ---
            if v_par == -1 or v_impar == -1:
                if i == 0:
                    # REGLA 1: La cinta 0 siempre a velocidad 1.0
                    vel = 1.0
                else:
                    # REGLA 2: El resto aleatorio entre 1 y 2 (en pasos de 0.25)
                    opciones_velocidad = [1.0, 1.25, 1.5, 1.75, 2.0]
                    vel = random.choice(opciones_velocidad)

            # --- MODOS NORMALES ---
            else:
                if i % 2 == 0:
                    vel = v_par
                else:
                    vel = v_impar

            cintas.append(Cinta(i, xi, xf, y, dire, i // 2, vel))
            y -= 20

        return cintas