"""
Created by Álvaro Carpintero López nov 2025
Universidad Carlos III de Madrid
"""
import pyxel

class TableroPruebas:
    def __init__(self):
        pyxel.init(512, 256, title="Tablero de Pruebas")
        pyxel.image(0).load(0, 0, 'assets/mario.png')

        # Fondo de color para ver contraste
        self.bg_color = 1

        pyxel.run(self.update, self.draw)

    def update(self):
        # Aquí NO hacemos nada aún
        pass

    def draw(self):
        # Limpia toda la pantalla
        pyxel.cls(self.bg_color)

        # ------------------------------------------cd
        # EJEMPLO: DIBUJAR PUNTOS EN DISTINTAS ZONAS
        # ------------------------------------------

        pyxel.text(10, 10, "Prueba en x=10, y=10", 7)
        pyxel.text(200, 10, "x=200, y=10", 10)
        pyxel.text(400, 10, "x=400, y=10", 8)

        # ------------------------------------------
        # EJEMPLO: PROBAR COORDENADAS
        # Toca estas coordenadas hasta que quede bien
        # ------------------------------------------

        pyxel.rect(460, 3, 40, 12, 2)  # cajita para ver espacio del marcador
        pyxel.text(475, 5, "12", 7)    # texto dentro de la cajita

        pyxel.blt(50, 50, 0, 0, 0, 32, 32, 0)
        # Puedes probar iconos aquí cuando los tengas:
        # pyxel.blt(20, 20, 0, 0, 0, 16, 16, 0)

# Ejecutar el tablero:
TableroPruebas()
