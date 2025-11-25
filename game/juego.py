"""
Created by Álvaro Carpintero López nov 2025
Universidad Carlos III de Madrid
"""

import random
from game.niveles import Nivel
from game.entidades.camion import Camion
from game.entidades.cinta import Cinta
from game.entidades.personajes import Personaje
from game.entidades.jefe import Jefe
from game.entidades.paquete import Paquete


class Juego:

    def __init__(self, dificultad: str):
        self.__nivel = Nivel(dificultad)

        self.__game_over = False
        self.__victoria = False
        self.__contador_paquetes = 0

        self.__jefe = Jefe(dificultad)

        self.__camion = Camion(
            capacidad=self.__nivel.capacidad_camion,
            x=200, y=20
        )

        self.__cintas = []
        for i in range(self.__nivel.num_cintas):
            tipo = "par" if i % 2 == 0 else "impar"
            velocidad = self.__nivel.get_velocidad_para_cinta()

            nueva_cinta = Cinta(id_cinta=i, tipo=tipo, velocidad=velocidad)
            self.__cintas.append(nueva_cinta)

        self.__personajes = [
            Personaje("Mario", piso_actual=0),
            Personaje("Luigi", piso_actual=1)
        ]


    @property
    def cintas(self):
        return self.__cintas

    @property
    def personajes(self):
        return self.__personajes

    @property
    def camion(self):
        return self.__camion

    @property
    def jefe(self):
        return self.__jefe

    @property
    def nivel_actual(self):
        return self.__nivel

    @property
    def ha_ganado(self):
        return self.__victoria

    @property
    def ha_perdido(self):
        return self.__game_over


    def actualizar(self):

        if self.__game_over or self.__victoria:
            return
        if self.__camion.esta_lleno():
            self.__victoria = True
            return
        if self.__jefe.fallos >= self.__nivel.fallos_maximos:
            self.__game_over = True
            return

        self.__generar_paquetes()

    def __generar_paquetes(self):

        if random.randint(0, 100) < 2:
            cinta_random = random.choice(self.__cintas)

            self.__contador_paquetes += 1
            nuevo_paquete = Paquete(id_paquete=self.__contador_paquetes, contenido="lleno")

            cinta_random.agregar_paquete(nuevo_paquete)


    def mover_personaje(self, indice_personaje: int, direccion: int):

        p = self.__personajes[indice_personaje]
        nuevo_piso = p.piso_actual + direccion

        if 0 <= nuevo_piso < self.__nivel.num_cintas:
            p.piso_actual = nuevo_piso