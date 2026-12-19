# -*- coding: utf-8 -*-
# ==========================================================
# CLASE: Restaurante
# ----------------------------------------------------------
# Administra los productos y clientes del restaurante.
# Utiliza dos listas para almacenar los objetos registrados.
# No define los datos de cada entidad: esa responsabilidad
# corresponde a las clases Producto y Cliente.
# ==========================================================
class Restaurante:
    def __init__(self, nombre):
        """Crea el restaurante e inicializa sus listas vacías."""
        self.nombre = nombre
        self.productos = []  # Guarda objetos de la clase Producto.
        self.clientes = []   # Guarda objetos de la clase Cliente.

    def agregar_producto(self, producto):
        """Registra un producto en la lista mediante append()."""
        self.productos.append(producto)

    def agregar_cliente(self, cliente):
        """Registra un cliente en la lista mediante append()."""
        self.clientes.append(cliente)

    def mostrar_productos(self):
        """Recorre e imprime todos los productos registrados.

        print() utiliza el método __str__() de cada producto.
        """
        for producto in self.productos:
            print(producto)

    def mostrar_clientes(self):
        """Recorre e imprime todos los clientes registrados.

        print() utiliza el método __str__() de cada cliente.
        """
        for cliente in self.clientes:
            print(cliente)
