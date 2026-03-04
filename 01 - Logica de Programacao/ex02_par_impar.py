# ============================================
#  EXERCÍCIO 02 — Par ou Ímpar + Positivo/Negativo
#  Pratique: condicionais (if/elif/else), operador %
# ============================================

print("=== PAR OU ÍMPAR ===\n")

numero = int(input("Digite um número inteiro: "))

# Verificar par ou ímpar
# DICA: um número é par se o resto da divisão por 2 for 0
if numero % 2 == 0:
    print(f"{numero} é PAR")
else:
    print(f"{numero} é ÍMPAR")

# Verificar se é positivo, negativo ou zero
if numero > 0:
    print(f"{numero} é POSITIVO")
elif numero < 0:
    print(f"{numero} é NEGATIVO")
else:
    print("O número é ZERO")

# DESAFIO: verifique também se o número é divisível por 3 e por 5
