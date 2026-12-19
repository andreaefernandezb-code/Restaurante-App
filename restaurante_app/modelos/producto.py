# -*- coding: utf-8 -*-
# ==========================================================
# CLASE: Producto
# ----------------------------------------------------------
# Representa un plato o bebida disponible en el restaurante.
# Cada objeto almacena el nombre, la categoría y el precio.
# Ejemplo: Producto("Encebollado", "Plato típico", 3.00)
# ==========================================================
class Producto:
    def __init__(self, nombre, categoria, precio):
        """Inicializa los datos de un producto.

        nombre: nombre del plato o bebida.
        categoria: tipo de producto (plato típico o bebida).
        precio: valor del producto en dólares.
        """
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio

    def mostrar_informacion(self):
        """Devuelve el nombre, la categoría y el precio del producto."""
        return f"Producto: {self.nombre} | Categoría: {self.categoria} | Precio: ${self.precio:.2f}"

    def __str__(self):
        """Indica cómo mostrar el objeto al usar print(producto)."""
        return self.mostrar_informacion()
