# -*- coding: utf-8 -*-
# ==========================================================
# ARCHIVO PRINCIPAL: main.py
# ----------------------------------------------------------
# Es el punto de inicio del sistema de restaurante.
# Importa las clases, crea objetos, los registra y muestra
# sus datos. No requiere un menú interactivo.
# ==========================================================

# IMPORTACIÓN DE CLASES
# Se utilizan clases definidas en las carpetas modelos y servicios.
from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante

# CREACIÓN DE PRODUCTOS
# Cada objeto contiene nombre, categoría y precio en dólares.
producto1 = Producto("Encebollado", "Plato típico", 3.00)
producto2 = Producto("Yapingacho", "Plato típico", 3.50)
producto3 = Producto("Guatita", "Plato típico", 3.00)
producto4 = Producto("Jugo de Naranja", "Bebida", 1.00)
producto5 = Producto("Coca Cola", "Bebida", 1.00)

# CREACIÓN DE CLIENTES
# Se almacena nombre completo, cédula de identidad y teléfono.
cliente1 = Cliente("Tomas Hurias Sánchez Rodráguez", "0952467785", "0939130056")
cliente2 = Cliente("Yanaida Shaddai Sánchez Fernández", "0965802911", "0983662575")

# CREACIÓN DEL RESTAURANTE
# El servicio central administra las listas de registros.
restaurante = Restaurante("Sabor Típico del Ecuador")

# REGISTRO DE PRODUCTOS
# Se agregan los cinco objetos a la lista del restaurante.
restaurante.agregar_producto(producto1)
restaurante.agregar_producto(producto2)
restaurante.agregar_producto(producto3)
restaurante.agregar_producto(producto4)
restaurante.agregar_producto(producto5)

# REGISTRO DE CLIENTES
# Se agregan los dos objetos a la lista de clientes.
restaurante.agregar_cliente(cliente1)
restaurante.agregar_cliente(cliente2)

# VISUALIZACIÓN EN CONSOLA
# Los métodos del servicio recorren las listas e imprimen
# los objetos con la representación definida en __str__().
print(f"=== RESTAURANTE {restaurante.nombre.upper()} ===")
print("\n=== MENÚ DE PRODUCTOS ===")
restaurante.mostrar_productos()
print("\n=== CLIENTES REGISTRADOS ===")
restaurante.mostrar_clientes()
