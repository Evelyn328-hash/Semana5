# Sistema de Gestión de Restaurante

## Descripción
Este proyecto consiste en una aplicación básica desarrollada en Python utilizando Programación Orientada a Objetos (POO). El sistema permite registrar productos del menú y clientes del restaurante, almacenando la información mediante objetos y organizando el código en diferentes módulos para facilitar su comprensión y mantenimiento.

## Estructura del Proyecto

restaurante_app/
├── modelos/
│   ├── __init__.py
│   ├── producto.py
│   └── cliente.py
├── servicios/
│   ├── __init__.py
│   └── restaurante.py
└── main.py

## Funcionalidades
- Crear objetos de tipo Producto.
- Crear objetos de tipo Cliente.
- Registrar productos en el restaurante.
- Registrar clientes en el restaurante.
- Mostrar la información almacenada.
- Organizar el programa mediante módulos y clases.

## Conceptos Aplicados
### Identificadores Descriptivos
Se utilizan nombres claros y significativos para clases, métodos, atributos y variables, facilitando la lectura y comprensión del código.
Ejemplos:
- Producto
- Cliente
- Restaurante
- codigo
- nombre
- precio
- disponible
- id_cliente
- telefono
- agregar_producto()
- agregar_cliente()
- mostrar_productos()
- mostrar_clientes()

### Tipos de Datos
Durante el desarrollo del programa se utilizan diferentes tipos de datos:
| Tipo | Ejemplo |
|------|---------|
| str | nombre, telefono |
| int | codigo, id_cliente |
| float | precio |
| bool | disponible |

### Anotaciones de Tipos
Se emplean anotaciones de tipos para indicar el tipo de dato esperado en parámetros y valores de retorno:
codigo: int
nombre: str
precio: float
disponible: bool
def _init_(self, codigo: int, nombre: str, precio: float, disponible: bool):
def _str_(self) -> str:

### Estructuras de Datos Compuestas
La clase  Restaurante  utiliza listas para almacenar múltiples objetos:
python
self.lista_productos = []
self.lista_clientes = []
Estas estructuras permiten registrar varios productos y clientes dentro del sistema.

## Programación Orientada a Objetos
El proyecto aplica conceptos fundamentales de POO:
- Clases
- Objetos
- Atributos
- Métodos
- Modularidad
## Buenas Prácticas Aplicadas
- Uso de identificadores descriptivos.
- Organización del código en módulos.
- Separación de responsabilidades mediante clases.
- Uso de anotaciones de tipos.
- Comentarios claros para facilitar el aprendizaje.
- Archivo  main.py  como punto de entrada del programa.
