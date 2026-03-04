# ============================================
#  EXERCÍCIO 01 — Calculadora Básica
#  Pratique: variáveis, input, operadores
# ============================================

print("=== CALCULADORA BÁSICA ===\n")

# TODO: Leia dois números do usuário
num1 = float(input("Digite o primeiro número: "))
num2 = float(input("Digite o segundo número: "))

# TODO: Calcule e mostre as 4 operações
print(f"\n{num1} + {num2} = {num1 + num2}")
print(f"{num1} - {num2} = {num1 - num2}")
print(f"{num1} × {num2} = {num1 * num2}")

# Cuidado com divisão por zero!
if num2 != 0:
    print(f"{num1} ÷ {num2} = {num1 / num2:.2f}")
else:
    print("Divisão por zero não é possível!")

# DESAFIO: adicione mais operações (potência, resto da divisão)
