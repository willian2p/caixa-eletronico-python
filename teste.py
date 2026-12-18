def depositar(saldo, valor):
    return saldo + valor


def sacar(saldo, valor):
    return saldo - valor



saldo = 100
saldo = depositar(saldo, 50)
print(saldo)

saldo = sacar(saldo, 30)
print(saldo)