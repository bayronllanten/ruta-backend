
class StockInsuficiente(Exception):
    pass

class Producto:
    def __init__(self,nombre,precio):
        if precio <= 0:
            raise ValueError('No puedes vender un producto a 0')
        self.nombre = nombre
        self.precio = precio
        self.__stock = 0 
    def __str__(self):
            return f'{self.nombre} | ${self.precio} | stock: {self.stock}'

    def agregar_stock(self,cantidad):
        if cantidad <= 0:
            raise ValueError('No se puede agregar un producto con 0 stock')
        self.__stock += cantidad


    def vender(self,cantidad):
        if cantidad <= 0:
            raise ValueError('No se puede vender no hay stock')
        if cantidad > self.__stock:
            raise StockInsuficiente('No hay stock')
        self.__stock -= cantidad

    @property
    def stock(self):
        return self.__stock



