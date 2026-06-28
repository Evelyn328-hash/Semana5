class Producto:
    def __init__(self, codigo: int, nombre: str, precio: float, disponible: bool):
        self.codigo = codigo
        self.nombre = nombre
        self.precio = precio
        self.disponible = disponible

    def __str__(self)-> str:
        estado = "Disponible" if self.disponible else "No disponible"
        return f"Código: {self.codigo}, Nombre: {self.nombre}, Precio: ${self.precio:.2f}, Estado: {estado}"