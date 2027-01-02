from abc import ABC, abstractmethod


class MedioPago(ABC):
    @abstractmethod
    def calcular_total(self,monto):
        pass


class Efectivo(MedioPago):
    def calcular_total(self,monto):
        return monto * 0.95
    
class Debito(MedioPago):
    def calcular_total(self,monto):
            return monto
    
class Credito(MedioPago):
     def calcular_total(self,monto):
            return monto * 1.03


def cobrar(medio_pago,monto):
    return medio_pago.calcular_total(monto)


for medio in [Efectivo(), Debito(), Credito()]:
    print(cobrar(medio, 10000))

class Cheque(MedioPago):
    pass

