class Cliente:
    """Clase que representa a un cliente del restaurante"""
    def __init__(self, nombre: str, cedula: str):
        self.nombre = nombre
        self.cedula = cedula

    def __str__(self):
        return f"Cliente: {self.nombre} | Cédula: {self.cedula}"