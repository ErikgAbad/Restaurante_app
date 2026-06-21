import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parent.parent))

from modelos.producto import Producto
from modelos.cliente import Cliente

class Restaurante:
    def __init__(self, nombre_restaurante: str):
        self.nombre_restaurante = nombre_restaurante
        self.menu_productos = []

    def agregar_producto(self, producto: Producto):
        self.menu_productos.append(producto)

    def mostrar_menu(self):
        """Muestra el menú sin usar categoría"""
        print(f"\n--- MENÚ DE {self.nombre_restaurante.upper()} ---")
        if not self.menu_productos:
            print("El menú está vacío.")
            return
        for idx, prod in enumerate(self.menu_productos, 1):
            # ✅ AQUÍ ESTÁ EL CAMBIO: ya no usamos .categoria
            print(f"{idx}. {prod.nombre} - ${prod.precio:.2f}")
        print("-" * 35)

    def generar_factura(self, cliente: Cliente, productos_comprados: list[Producto]):
        print("\n" + "=" * 45)
        print("        FACTURA SIMULADA        ")
        print("=" * 45)
        print(f"Restaurante: {self.nombre_restaurante}")
        print(f"Cliente: {cliente.nombre}")
        print(f"Cédula/RUC: {cliente.cedula}")
        print("-" * 45)
        total = 0.0
        for p in productos_comprados:
            print(f"{p.nombre:<25} ${p.precio:>8.2f}")
            total += p.precio
        print("-" * 45)
        print(f"TOTAL A PAGAR:            ${total:>8.2f}")
        print("=" * 45)