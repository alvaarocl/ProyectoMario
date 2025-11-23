class Jefe:
    def __init__(self, nombre: str = "The Boss"):
        self.__nombre = nombre

    @property
    def nombre(self) -> str:
        return self.__nombre

    def aparecer(self, motivo: str):
        # Motivo: "caida_paquete" o "fin_descanso"
        return f"{self.__nombre} aparece porque: {motivo}"

    def __str__(self):
        return self.__nombre