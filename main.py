def ler_valor(mensagem):
    while True:
        try:
            return int(input(mensagem))
        except ValueError:
            print("Digite somente números")

def depositar(saldo, valor):
    return saldo + valor


def sacar(saldo, valor):
    return saldo - valor

saldo = 100
extrato = []
while True:
    print("1 - Ver saldo")
    print("2 - Depositar")
    print("3 - Sacar")
    print("4 - Extrato")
    print("5 - Sair")


    opcao = input("Escolha uma opcao: ").strip()
    if opcao == "1":
        print("Seu saldo é:", saldo)

    elif opcao == "2":
        try:
            deposito = int(input("Insira o valor do deposito: "))
            if deposito > 0:
                saldo = depositar(saldo, deposito)
                extrato.append(f"Deposito: {deposito}")
                print("Seu saldo é:", saldo)
            else:
                print("Valor invalido!")
        except ValueError:
            print("Digite somente números")

    elif opcao == "3":
        try:
            saque = int(input("Insira o valor do saque: "))
            if saque <= 0:
                print("Valor invalido!")
            elif saque > saldo:
                print("Saldo insuficiente!")
            else:
                saldo = sacar(saldo, saque)
                extrato.append(f"Saque: {saque}")
                print("Seu saldo é:", saldo)
        except ValueError:
            print("Digite somente números")

    elif opcao == "4":
        for operacao in extrato:
            print(operacao)

    elif opcao == "5":
        break
    else:
        print("Opcao invalida!")
print("Ate Logo")