""" fazer um software que receba do usuario os gastos e a renda, e devolva um valor considerando positivo ou negativo """
import funcoes_gastos
renda = funcoes_gastos.somar_renda()
gastos = funcoes_gastos.somar_gastos()

soma = renda - gastos

print(f"você recebe {renda}, tem gastos de {gastos}, ficando com {soma}")
match soma:
    case s if s < 0:
        print("você terminou no negativo")
    case s if s > 0:
        print("você terminou no positivo")
    case _:
        print("você terminou neutro")