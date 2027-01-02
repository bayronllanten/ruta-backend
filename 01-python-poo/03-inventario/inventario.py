from producto import Producto,StockInsuficiente

class Inventario:
    def __init__(self):
        self.productos = {}

    def agregar(self, producto):
        if producto.nombre in self.productos:
            raise ValueError(f'Ya existe {producto.nombre}')
        self.productos[producto.nombre] = producto

    def buscar(self, nombre):
        if nombre not in self.productos:
                raise ValueError(f'No existe {nombre}')
        return self.productos[nombre]

    def valor_total(self):
        acumulador = 0
        for p in self.productos.values():
            total = p.stock * p.precio
            acumulador += total 
        return acumulador


         
inventario = Inventario()
print(inventario.valor_total())        # prueba 1: inventario vacío → 0

chocolate = Producto("Chocolate", 1000)
chicle = Producto("Chicle", 200)
galleta = Producto("Galleta", 500)

inventario.agregar(chocolate)
inventario.agregar(chicle)
inventario.agregar(galleta)
print(inventario.valor_total())        # prueba 2: sin stock → 0

chocolate.agregar_stock(10)

chicle.agregar_stock(5)
print(inventario.valor_total())        # prueba 3 → 11000

galleta.agregar_stock(4)
print(inventario.valor_total())        # prueba 4 → 13000

chocolate.vender(3)
print(inventario.valor_total())        # prueba 5 → 10000

for producto in inventario.productos.values():
    print(producto)


try:
    chicle.vender(100)
except StockInsuficiente as error:
    print(error)