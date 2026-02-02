def somar_gastos():
    gastos = []

    while True:
        gasto = input("digite 'sair' ou digite seus gastos: ").lower()
        if gasto == "sair":
            break

        try:
            valor = float(gasto)
            gastos.append(valor)
        except:
            print("digite um numero valido: ")

    return sum(gastos)

def somar_renda():
    rendas = []

    while True:
        renda = input("digite 'sair' ou digite suas rendas:  ").lower()
        if renda == "sair":
            break
        try:
            valor = float(renda)
            rendas.append(valor)
        except:
            print("digite um numero valido: ")

    return sum(rendas)

