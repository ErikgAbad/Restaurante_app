# 📋 Sistema de Gestión para Restaurante

**Estudiante:** Erikg Abad
**Cédula / Identificación:** 1900862044
**Universidad:** Universidad Estatal Amazónica
**Carrera / Programa:** Tecnologías de la Información
**Asignatura:** Programación Orientada a Objetos
**Docente:** Kevin Bolívar Lascano Sánchez
**Fecha de entrega:** 21 de junio de 2026

---

## 📖 Descripción del Proyecto
Esta aplicación es un sistema completo desarrollado en lenguaje Python, diseñado para gestionar de forma sencilla y organizada las operaciones básicas de un restaurante. Fue construido aplicando el paradigma de **Programación Orientada a Objetos**, lo que permite estructurar el código de forma clara, reutilizable y fácil de mantener.

Las funciones principales que realiza el sistema son:
✅ Registrar productos en el menú con su nombre y precio
✅ Mostrar el listado completo de productos disponibles
✅ Almacenar los datos de identificación de los clientes
✅ Crear pedidos seleccionando los productos deseados
✅ Generar una factura detallada con el desglose de cada artículo y el total final a pagar

---

## 📂 Organización y Estructura del Proyecto
El proyecto sigue un modelo **modular y por capas**, separando cada función en archivos independientes para facilitar su lectura, modificación y ampliación. La estructura completa es la siguiente:

restaurante_app/

├── 📁 modelos/ # Capa de datos / Entidades

│ ├── init.py # Indica que esta carpeta es un módulo de Python

│ ├── cliente.py # Define la estructura de datos del cliente

│ └── producto.py # Define la estructura de datos de cada producto

├── 📁 servicios/ # Capa de lógica y operaciones del negocio

│ ├── init.py # Indica que esta carpeta es un módulo de Python

│ └── restaurante.py # Contiene todas las funciones para gestionar el sistema

├── 📄 main.py # Archivo principal: punto de inicio de ejecución

└── 📄 README.md # Documentación completa del proyecto

### 🧩 Explicación detallada de cada parte

#### 🔹 Carpeta `modelos`
Contiene exclusivamente la definición de las clases que representan los elementos del sistema. Aquí solo se guardan los atributos, sin incluir operaciones complejas:
- **`producto.py`**: Almacena el nombre y precio de cada plato, bebida o postre.
  ```python
  class Producto:
      def __init__(self, nombre: str, precio: float):
          self.nombre = nombre
          self.precio = precio

      def __str__(self):
          return f"{self.nombre} - ${self.precio:.2f}"

          cliente.py
          class Cliente:
    def __init__(self, nombre: str, cedula: str):
        self.nombre = nombre
        self.cedula = cedula
        from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante

def main():
    mi_restaurante = Restaurante("Sabor Ecuatoriano")

    mi_restaurante.agregar_producto(Producto("Encebollado", 4.50))
    mi_restaurante.agregar_producto(Producto("Arroz con Pollo", 5.25))
    mi_restaurante.agregar_producto(Producto("Seco de Chivo", 6.00))
    mi_restaurante.agregar_producto(Producto("Jugo de Maracuyá", 1.25))
    mi_restaurante.agregar_producto(Producto("Postre de Naranjilla", 2.00))

    mi_restaurante.mostrar_menu()

    cliente = Cliente("Juan Pérez", "1701234567")

    pedido = [
        Producto("Encebollado", 4.50),
        Producto("Jugo de Maracuyá", 1.25)
    ]

    mi_restaurante.generar_factura(cliente, pedido)

if __name__ == "__main__":
    main()
    cd D:\HP\Desktop\restaurante_app
    python main.py
    --- MENÚ DE SABOR ECUATORIANO ---
1. Encebollado - $4.50
2. Arroz con Pollo - $5.25
3. Seco de Chivo - $6.00
4. Jugo de Maracuyá - $1.25
5. Postre de Naranjilla - $2.00
-----------------------------------

=============================================
              FACTURA SIMULADA              
=============================================
Restaurante: Sabor Ecuatoriano
Cliente: Juan Pérez
Cédula: 1701234567
---------------------------------------------
Encebollado               $    4.50
Jugo de Maracuyá          $    1.25
---------------------------------------------
SUBTOTAL                  $    5.75
IVA 12%                   $    0.69
TOTAL A PAGAR             $    6.44
=============================================
¡Gracias por su visita!
=============================================
