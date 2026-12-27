# ===== GERADOR DE SENHAS =====

import secrets
import string

def gerar_senha(tamanho, usar_numeros, usar_simbolos):
  caracteres = string.ascii_letters      # letras a-z e A-Z
  if usar_numeros:
    caracteres += string.digits           # 0123456789
  if usar_simbolos:
    caracteres += string.punctuation       # !@#$%&*...

  senha = ""

  for _ in range(tamanho):
    senha += secrets.choice(caracteres)  # sorteia 1 caractere seguro
  return senha

def perguntar_sim_nao(pergunta):
  resposta = input(pergunta + " (s/n): ").strip().lower()
  return resposta == "s"

print("=" * 30)
print("   GERADOR DE SENHAS")
print("=" * 30)

tamanho = int(input("Tamanho da senha (mínimo 8): "))
if tamanho < 8:
  print("Muito curta! Somente 8 carcters7.")
  tamanho = 8


usar_numeros = perguntar_sim_nao("Incluir números?")
usar_simbolos = perguntar_sim_nao("Incluir símbolos?")


print("\nSuas senhas:")
for i in range(1, 4):
    print(f"{i}. {gerar_senha(tamanho, usar_numeros, usar_simbolos)}")



