class Jefe:
    def __init__(self, nombre: str = "The Boss"):
        self._nombre = nombre

    @property
    def nombre(self) -> str:
        return self._nombre

    def aparecer(self, motivo: str):
        # Motivo: "caida_paquete" o "fin_descanso"
        return f"{self._nombre} aparece porque: {motivo}"

    def __str__(self):
        return self._nombre