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
            raise ValueError('No puedes vender mas de lo que hay')
        self.__stock -= cantidad
    
    @property
    def stock(self):
        return self.__stock
    

class ProductoPerecible(Producto):
    def __init__(self, nombre, precio, fecha_vencimiento):
        super().__init__(nombre, precio)
        self.fecha_vencimiento = fecha_vencimiento
    def __str__(self):
        return f'{super().__str__()} | Fecha Vencimiento: {self.fecha_vencimiento}'    

    
yogurt = ProductoPerecible("Yogurt", 500, "10-01-2027")
yogurt.agregar_stock(10)
yogurt.vender(1)
print(yogurt)

