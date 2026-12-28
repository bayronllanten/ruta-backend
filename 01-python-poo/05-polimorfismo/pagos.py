class Efectivo:
    def calcular_total(self,monto):
        return monto * 0.95
    
class Debito:
    def calcular_total(self,monto):
            return monto
    
class Credito:
     def calcular_total(self,monto):
            return monto * 1.03


def cobrar(medio_pago,monto):
    return medio_pago.calcular_total(monto)


for medio in [Efectivo(), Debito(), Credito()]:
    print(cobrar(medio, 10000))