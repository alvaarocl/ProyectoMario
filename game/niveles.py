"""
Created by Álvaro Carpintero López nov 2025
Universidad Carlos III de Madrid
"""
import random

configuracion_niveles = {
    "facil": {
        "num_cintas": 5,
        "velocidad_base": 1.0,
        "capacidad_camion": 10,
        "intervalo_jefe": 3,       # El jefe perdona cada 3 repartos
        "fallos_maximos": 5
    },
    "medio": {
        "num_cintas": 7,
        "velocidad_base": 2.0,
        "capacidad_camion": 20,
        "intervalo_jefe": 5,
        "fallos_maximos": 3
    },
    "extremo": {
        "num_cintas": 9,
        "velocidad_base": 3.5,
        "capacidad_camion": 30,
        "intervalo_jefe": 5,
        "fallos_maximos": 1
    },
    "crazy": {
        "num_cintas": 9,
        "velocidad_base": -1,      # -1 indica velocidad aleatoria
        "capacidad_camion": 50,
        "intervalo_jefe": 0,       # 0 indica que NUNCA perdona fallos
        "fallos_maximos": 1
    }
}

class Nivel:
    def __init__(self, dificultad: str):
        dificultad = dificultad.lower()
        if dificultad not in configuracion_niveles:
            raise ValueError(f"Dificultad '{dificultad}' no válida. Opciones: {list(configuracion_niveles.keys())}")

        config = configuracion_niveles[dificultad]

        # ATRIBUTOS PRIVADOS (DOBLE GUION BAJO)
        self.__nombre = dificultad
        self.__num_cintas = config["num_cintas"]
        self.__velocidad_base = config["velocidad_base"]
        self.__capacidad_camion = config["capacidad_camion"]
        self.__intervalo_jefe = config["intervalo_jefe"]
        self.__fallos_maximos = config["fallos_maximos"]

    @property
    def nombre(self):
        return self.__nombre

    @property
    def num_cintas(self):
        return self.__num_cintas

    @property
    def capacidad_camion(self):
        return self.__capacidad_camion

    @property
    def intervalo_jefe(self):
        return self.__intervalo_jefe

    @property
    def fallos_maximos(self):
        return self.__fallos_maximos

    def get_velocidad_para_cinta(self):
        velocidad_final = 0.0

        if self.__velocidad_base == -1:
            velocidad_final = round(random.uniform(2.0, 5.0), 1)
        else:
            velocidad_final = self.__velocidad_base

        return velocidad_final

    def __str__(self):
        return (f"Nivel {self.__nombre.upper()}: {self.__num_cintas} cintas, "
                f"Meta {self.__capacidad_camion} paquetes.")

