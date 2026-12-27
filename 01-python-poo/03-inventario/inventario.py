from producto import Producto

class Inventario:
    def __init__(self):
        self.productos = {}

    def agregar(self, producto):
        if producto.nombre in self.productos:
            raise ValueError(f'Ya existe {producto.nombre}')
        self.productos[producto.nombre] = producto

inventario = Inventario()
chocolate = Producto("Chocolate", 1000)

try:
    inventario.agregar(chocolate)
    inventario.agregar(chocolate)   # esta debe fallar
except ValueError as error:
    print(error)

print(len(inventario.productos))
print(inventario.productos["Chocolate"].precio)