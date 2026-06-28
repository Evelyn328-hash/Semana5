from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante

mi_restaurante = Restaurante("El Buen Sabor Amazónico")

producto1 = Producto(1,"Maito de Tilapia", 3.50, True)
producto2 = Producto(2, "Caldo de Gallina Criolla", 4.25, True)
producto3 = Producto(3, "Jugo de Naranja", 1.50, False)
producto4 = Producto(4, "Jugo de Guayusa", 1.00, True)

cliente1 = Cliente(101, "Evelyn Montes", "0987654321")
cliente2 = Cliente(102, "Carlos Rojas", "0963521874")
cliente3 = Cliente(103, "Sindina Grefa", "0952349487")
cliente4 = Cliente(104, "Brishy Ashanga", "0911993892")

mi_restaurante.agregar_producto(producto1)
mi_restaurante.agregar_producto(producto2)
mi_restaurante.agregar_producto(producto3)
mi_restaurante.agregar_producto(producto4)

mi_restaurante.agregar_cliente(cliente1)
mi_restaurante.agregar_cliente(cliente2)
mi_restaurante.agregar_cliente(cliente3)
mi_restaurante.agregar_cliente(cliente4)

mi_restaurante.mostrar_productos()
mi_restaurante.mostrar_clientes()