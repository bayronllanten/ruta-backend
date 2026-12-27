
class CuentaBancaria:
    def __init__(self,titular):
        self.titular = titular
        self.__saldo = 0

    def depositar(self,monto):
        if monto <= 0:
            raise ValueError('Monto inferior o igual a 0')
       
        saldo_nuevo = self.__saldo + monto
        self.__saldo = saldo_nuevo
        
    def retirar(self,monto):
        if monto <= 0:
            raise ValueError('No puedes retirar 0 o inferior')
        elif monto > self.__saldo:
            raise ValueError('no puedes retirar saldo mayor al que tienes')
        else:
            retirar =  self.__saldo - monto
            self.__saldo = retirar

    @property
    def saldo(self):
        return self.__saldo

cuenta_bayron = CuentaBancaria("Bayron")
cuenta_bayron.depositar(2000)
cuenta_bayron.retirar(500)
print(cuenta_bayron.saldo)        

try:
    cuenta_bayron.retirar(10000)
except ValueError as error:
    print(error)