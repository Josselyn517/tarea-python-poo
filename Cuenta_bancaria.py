class CuentaBancaria:
    def __init__(self, titular, saldo, numero_cuenta):
        # Atributos
        self.titular = titular
        self.saldo = saldo
        self.numero_cuenta = numero_cuenta

    # Método para depositar dinero
    def depositar(self, monto):
        if monto > 0:
            self.saldo += monto
            print(f"Depósito exitoso de ${monto}. Nuevo saldo: ${self.saldo}")
        else:
            print("El monto debe ser mayor a 0.")

    # Método para retirar dinero
    def retirar(self, monto):
        if monto > self.saldo:
            print("Fondos insuficientes.")
        elif monto > 0:
            self.saldo -= monto
            print(f"Retiro exitoso de ${monto}. Nuevo saldo: ${self.saldo}")
        else:
            print("El monto debe ser mayor a 0.")

    def mostrar_info(self):
        print(f"\nTitular: {self.titular}")
        print(f"Número de cuenta: {self.numero_cuenta}")
        print(f"Saldo actual: ${self.saldo}")


cuenta1 = CuentaBancaria("Ana López", 500, "001-ABC")
cuenta2 = CuentaBancaria("Carlos Pérez", 1200, "002-XYZ")

cuenta1.mostrar_info()
cuenta1.depositar(200)
cuenta1.retirar(100)

cuenta2.mostrar_info()
cuenta2.retirar(300)
cuenta2.depositar(500)
print()