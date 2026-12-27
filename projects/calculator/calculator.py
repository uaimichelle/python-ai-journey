# ===== CALCULADORA COM FUNÇÕES =====

def somar(a, b):
    return a + b

def subtrair(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def potenciar(a, b):
    return a ** b

def dividir(a, b):
    if b == 0:
        return None          # sinal de que não deu para calcular
    return a / b

def ler_numero(mensagem):
    return float(input(mensagem))

def mostrar_menu():
    print("\n" + "=" * 30)
    print("   CALCULADORA")
    print("=" * 30)
    print("1 - Somar")
    print("2 - Subtrair")
    print("3 - Multiplicar")
    print("4 - Dividir")
    print("5 - Potenciação")
    print("6 - Sair")


while True:
    mostrar_menu()
    opcao = input("Escolha uma opção: ")

    if opcao == "6":
        print("Até a próxima!")
        break

    if opcao not in ["1", "2", "3", "4", "5"]:
        print("Opção inválida!")
        continue

    n1 = ler_numero("Primeiro número: ")
    n2 = ler_numero("Segundo número: ")

    if opcao == "1":
        resultado = somar(n1, n2)
    elif opcao == "2":
        resultado = subtrair(n1, n2)
    elif opcao == "3":
        resultado = multiplicar(n1, n2)
    elif opcao == "4":
        resultado = dividir(n1, n2)
    elif opcao == "5":
        resultado = potenciar(n1, n2)

    if resultado is None:
        print("Não é possível dividir por zero!")
    else:
        print(f"Resultado: {resultado:.2f}")