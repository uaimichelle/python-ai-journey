# ===== CADASTRO À PROVA DE ERROS =====

import json

ARQUIVO = "cadastro.json"

def ler_texto(mensagem):
  while True:
    texto = input(mensagem).strip()

    if texto != "":
      return texto

    print("Não pode ficar vazio")

def ler_inteiro(mensagem, minimo, maximo):
  while True:

    try:
      numero = int(input(mensagem))

    except ValueError:
      print("Digite um número inteiro.")
      continue

    if numero < minimo or numero > maximo:
      print(f"O valor deve estar entre {minimo} e {maximo}.")
      continue
    
    else:
      return numero

def ler_decimal(mensagem, minimo):
  while True:
    try:
      numero = float(input(mensagem).replace(",", "."))

    except ValueError:
      print("Digite um número válido (ex.: 1.65 ou 1,65).")
      continue

    if numero < minimo:
      print(f"O valor deve ser pelo menos {minimo}.")
      continue
    else:
      return numero

def carregar_pessoas():
    try:
        with open(ARQUIVO, "r", encoding="utf-8") as arquivo:
            return json.load(arquivo)

    except FileNotFoundError:
        return []

    except json.JSONDecodeError:
        print("Arquivo danificado. Começando com a lista vazia.")
        return []

def salvar_pessoas(pessoas):
    with open(ARQUIVO, "w", encoding="utf-8") as arquivo:
        json.dump(pessoas, arquivo, ensure_ascii=False, indent=4)

pessoas = carregar_pessoas()


while True:
    print("\n" + "=" * 30)
    print("   CADASTRO")
    print("=" * 30)
    print("1 - Cadastrar pessoa")
    print("2 - Listar pessoas")
    print("3 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        nome = ler_texto("Nome: ").title()
        idade = ler_inteiro("Idade (0 a 120): ", 0, 120)
        altura = ler_decimal("Altura em metros (ex.: 1.65): ", 0.5)

        pessoas.append({
            "nome": nome,
            "idade": idade,
            "altura": altura
        })

        salvar_pessoas(pessoas)

        print(f"{nome} cadastrado(a)!")

    elif opcao == "2":
        if len(pessoas) == 0:
            print("Ninguém cadastrado ainda.")
        else:
            for numero, pessoa in enumerate(pessoas, 1):
                print(
                    f"{numero}. {pessoa['nome']} - "
                    f"{pessoa['idade']} anos - "
                    f"{pessoa['altura']:.2f} m"
                )

    elif opcao == "3":
        print("Até a próxima!")
        break

    else:
        print("Opção inválida!")