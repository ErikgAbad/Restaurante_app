from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante

def main():
    mi_restaurante = Restaurante("Sabor Ecuatoriano")

    # ✅ SOLO 2 valores: nombre y precio
    mi_restaurante.agregar_producto(Producto("Encebollado", 4.50))
    mi_restaurante.agregar_producto(Producto("Arroz con Pollo", 5.25))
    mi_restaurante.agregar_producto(Producto("Seco de Chivo", 6.00))
    mi_restaurante.agregar_producto(Producto("Jugo de Maracuyá", 1.25))
    mi_restaurante.agregar_producto(Producto("Postre de Naranjilla", 2.00))

    mi_restaurante.mostrar_menu()

    cliente = Cliente("Juan Pérez", "1701234567")

    # ✅ También en el pedido solo 2 valores
    pedido = [
        Producto("Encebollado", 4.50),
        Producto("Jugo de Maracuyá", 1.25)
    ]

    mi_restaurante.generar_factura(cliente, pedido)

if __name__ == "__main__":
    main()