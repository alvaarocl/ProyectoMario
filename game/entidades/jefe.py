class Jefe:
    def __init__(self, dificultad: str, nombre: str = "The Boss"):
        self._nombre = nombre
        self._fallos = 0

        # Configuración según dificultad
        if dificultad.lower() == "facil":
            self._intervalo_eliminar = 3
            self._puede_eliminar = True
        elif dificultad.lower() == "medio":
            self._intervalo_eliminar = 5
            self._puede_eliminar = True
        elif dificultad.lower() == "extremo":
            self._intervalo_eliminar = 5
            self._puede_eliminar = True
        elif dificultad.lower() == "crazy":
            self._intervalo_eliminar = 0
            self._puede_eliminar = False
        else:
            raise ValueError("Dificultad no válida")

        self._repartos = 0  # Para contar paquetes entregados

    # ---------- PROPIEDADES ----------
    @property
    def nombre(self):
        return self._nombre

    @property
    def fallos(self):
        return self._fallos

    @property
    def puede_eliminar_fallos(self):
        return self._puede_eliminar

    # ---------- MÉTODOS PRINCIPALES ----------
    def registrar_fallo(self, motivo: str):
        """
        Se llama cuando ocurre un fallo en el juego:
        caída de paquete, retraso, error del jugador...
        """
        self._fallos += 1
        return f"{self._nombre} aparece porque: {motivo}. Fallos totales: {self._fallos}"

    def registrar_reparto(self):
        """
        Llamado cuando un paquete llega al camión.
        Sirve para saber cuándo eliminar fallos.
        """
        self.__repartos += 1

        mensaje = None

        if self.__puede_eliminar and self.__repartos >= self.__intervalo_eliminar:
            self.__repartos = 0
            if self.__fallos > 0:
                self.__fallos -= 1
                mensaje = f"{self.__nombre} elimina un fallo. Fallos restantes: {self.__fallos}"

        return mensaje

    def reiniciar(self):
        """Reinicia fallos y repartos al empezar un nuevo nivel."""
        self.__fallos = 0
        self.__repartos = 0

    def __str__(self):
        return f"{self._nombre} (fallos actuales: {self._fallos})"
