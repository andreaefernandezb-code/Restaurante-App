# Restaurante App - Programación Orientada a Objetos en Python

**Estudiante:** Andrea Elizabeth Fernández Barragán  
**Asignatura:** Programación Orientada a Objetos  
**Actividad:** Semana 4 - Organización modular de un proyecto Python

## Descripción del sistema

Restaurante App es un sistema básico de gestión de restaurante desarrollado con Programación Orientada a Objetos (POO) en Python. Registra cinco productos del menú, con sus categorías y precios, y dos clientes, con nombre, cédula de identidad y teléfono. Muestra los datos en consola sin utilizar un menú interactivo.

## Estructura del proyecto

```text
restaurante_app/
├── modelos/
│   ├── producto.py
│   └── cliente.py
├── servicios/
│   └── restaurante.py
└── main.py
README.md
```

- **modelos/producto.py:** define la clase `Producto` y sus atributos `nombre`, `categoría` y `precio`.
- **modelos/cliente.py:** define la clase `Cliente` y sus atributos `nombre`, `cédula` y `teléfono`.
- **servicios/restaurante.py:** define la clase `Restaurante`, que guarda productos y clientes en listas y permite agregarlos y mostrarlos.
- **main.py:** importa las clases, crea los objetos, los registra y muestra los resultados.
- **README.md:** documenta el proyecto y su ejecución.

## Funcionamiento

1. El archivo principal crea cinco objetos `Producto` y dos objetos `Cliente`.
2. Se crea un objeto `Restaurante` llamado Sabor Típico del Ecuador.
3. Los métodos `agregar_producto()` y `agregar_cliente()` guardan los objetos en listas.
4. Los métodos `mostrar_productos()` y `mostrar_clientes()` recorren las listas y presentan los registros.
5. Los métodos especiales `__str__()` permiten imprimir la información de los objetos de forma legible.

## Productos registrados

| Producto | Categoría | Precio |
|---|---|---:|
| Encebollado | Plato típico | $3.00 |
| Yapingacho | Plato típico | $3.50 |
| Guatita | Plato típico | $3.00 |
| Jugo de Naranja | Bebida | $1.00 |
| Coca Cola | Bebida | $1.00 |

## Ejecución

Se requiere Python 3. Abrir una terminal dentro de la carpeta `restaurante_app` y ejecutar:

```bash
python main.py
```

En algunos sistemas se utiliza `python3 main.py`.

Los archivos Python incluyen la declaración `# -*- coding: utf-8 -*-` para indicar su codificación y permitir tildes y la letra ñ. En Python 3, UTF-8 ya es la codificación predeterminada de los archivos fuente.

## Conceptos de POO aplicados

- **Clases y objetos:** se crean instancias de `Producto`, `Cliente` y `Restaurante`.
- **Constructor `__init__()`:** establece los atributos iniciales de cada objeto.
- **Métodos:** permiten representar datos, agregar objetos y mostrar registros.
- **Método `__str__()`:** determina el texto que aparece al imprimir productos y clientes.
- **Importaciones:** conectan los módulos desde `main.py`.
- **Modularización:** separa las entidades, la gestión y la ejecución del programa.

## Reflexión

La modularización es importante porque permite organizar el programa en archivos con responsabilidades diferentes. Las clases de modelos representan los datos de los productos y clientes, mientras que el servicio administra sus registros y `main.py` coordina la ejecución. Esta separación facilita comprender el código, corregir errores y realizar cambios sin modificar todo el sistema.
