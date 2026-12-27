class Producto:
    def __init__(self,nombre,precio):
        if precio <= 0:
            raise ValueError('No puedes vender un producto a 0')
        self.nombre = nombre
        self.precio = precio
        self.__stock = 0 

    def agregar_stock(self,cantidad):
        if cantidad <= 0:
            raise ValueError('No se puede agregar un producto con 0 stock')
        self.__stock += cantidad


    def vender(self,cantidad):
        if cantidad <= 0:
            raise ValueError('No se puede vender no hay stock')
        if cantidad > self.__stock:
            raise ValueError('No puedes vender mas de lo que hay')
        self.__stock -= cantidad

    @property
    def stock(self):
        return self.__stock

try:
    p_nombre = input('Ingresa el nombre del producto: ')
    p_precio = int(input('Ingresa el precio del producto: '))
    producto = Producto(p_nombre,p_precio)
    producto.agregar_stock(10)
    producto.vender(1)
    print(f'{producto.nombre} (${producto.precio}): {producto.stock} unidades')
except ValueError as error:
    print(error)


