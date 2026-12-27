
# ===== AGENDA COM ARQUIVO =====

import json
import os

ARQUIVO = "agenda.json"


def carregar_agenda():
    if os.path.exists(ARQUIVO):
        try:
            with open(ARQUIVO, "r", encoding="utf-8") as arquivo:
                return json.load(arquivo)
        except json.JSONDecodeError:
            print("Erro: o arquivo da agenda está com dados inválidos.")
            return {}

    return {}


def salvar_agenda(agenda):
    with open(ARQUIVO, "w", encoding="utf-8") as arquivo:
        json.dump(agenda, arquivo, ensure_ascii=False, indent=4)


agenda = carregar_agenda()

print(f"{len(agenda)} contato(s) carregado(s).")


# ===== MENU PRINCIPAL =====

while True:

    print("\n" + "=" * 30)
    print("      AGENDA DE CONTATOS")
    print("=" * 30)

    print("1 - Adicionar contato")
    print("2 - Buscar contato")
    print("3 - Listar todos")
    print("4 - Remover contato")
    print("5 - Sair")

    opcao = input("Escolha uma opção: ")

    # ADICIONAR CONTATO
    if opcao == "1":

        nome = input("Nome: ").strip().title()

        if nome in agenda:
            print("Esse contato já existe!")

        else:
            telefone = input("Telefone: ").strip()
            email = input("E-mail: ").strip()

            agenda[nome] = {
                "telefone": telefone,
                "email": email
            }

            salvar_agenda(agenda)

            print(f"{nome} salvo com sucesso!")

    # BUSCAR CONTATO
    elif opcao == "2":

        nome = input("Nome para buscar: ").strip().title()

        if nome in agenda:
            dados = agenda[nome]

            print("\nContato encontrado!")
            print(f"Nome: {nome}")
            print(f"Telefone: {dados['telefone']}")
            print(f"E-mail: {dados['email']}")

        else:
            print("Contato não encontrado.")

    # LISTAR CONTATOS
    elif opcao == "3":

        if len(agenda) == 0:
            print("A agenda está vazia!")

        else:
            print("\n===== CONTATOS CADASTRADOS =====")

            for nome, dados in agenda.items():
                print(f"\nNome: {nome}")
                print(f"Telefone: {dados['telefone']}")
                print(f"E-mail: {dados['email']}")

    # REMOVER CONTATO
    elif opcao == "4":

        nome = input("Nome para remover: ").strip().title()

        if nome in agenda:
            del agenda[nome]

            salvar_agenda(agenda)

            print(f"{nome} removido com sucesso!")

        else:
            print("Contato não encontrado.")

    # SAIR
    elif opcao == "5":

        print("Até a próxima!")
        break

    else:
        print("Opção inválida!")
