# -*- coding: utf-8 -*-
# ==========================================================
# CLASE: Cliente
# ----------------------------------------------------------
# Representa a una persona registrada en el restaurante.
# Cada cliente tiene nombre, cédula de identidad y teléfono.
# La cédula y el teléfono se guardan como texto para conservar
# los ceros iniciales; no se realizan operaciones matemáticas.
# ==========================================================
class Cliente:
    def __init__(self, nombre, cedula, telefono):
        """Inicializa la información de un cliente.

        nombre: nombre completo del cliente.
        cedula: número de cédula de identidad.
        telefono: número de contacto.
        """
        self.nombre = nombre
        self.cedula = cedula
        self.telefono = telefono

    def mostrar_informacion(self):
        """Devuelve una cadena con los datos principales del cliente."""
        return f"Cliente: {self.nombre} | Cédula: {self.cedula} | Teléfono: {self.telefono}"

    def __str__(self):
        """Permite imprimir directamente el objeto Cliente."""
        return self.mostrar_informacion()
