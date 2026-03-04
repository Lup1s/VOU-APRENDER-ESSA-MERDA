# ============================================================
# EXERCÍCIO 04 — Calculadora com Tratamento de Erros
# Nível: Básico
# Tema: try/except, raise, exceções comuns
# ============================================================
#
# Crie uma calculadora interativa que trata todos os erros
# possíveis durante a execução.
#
# REQUISITOS:
# 1. Crie uma função calcular(a, b, operacao) que:
#    - Realiza: +, -, *, /
#    - Lança ZeroDivisionError se b=0 e operacao="/"
#    - Lança ValueError se operacao for inválida
#
# 2. Crie um loop de menu que:
#    - Pede os dois números ao usuário
#    - Pede a operação (+, -, *, /)
#    - Trata ValueError caso o usuário digite letras ao invés de número
#    - Trata ZeroDivisionError
#    - Continua rodando até o usuário digitar "sair"
#
# EXEMPLO DE USO:
# Número 1: abc
# ❌ Erro: 'abc' não é um número válido!
# Número 1: 10
# Número 2: 0
# Operação: /
# ❌ Erro: Divisão por zero!
# Número 1: 10
# Número 2: 3
# Operação: %
# ❌ Erro: Operação '%' inválida. Use +, -, * ou /
# Número 1: 10
# Número 2: 3
# Operação: /
# ✅ 10.0 / 3.0 = 3.3333
#
# 💡 Dicas:
#   - float(input(...)) pode lançar ValueError
#   - Coloque cada parte crítica em seu próprio try/except
#   - Use "sair" como palavra para encerrar o loop
# ============================================================

def calcular(a: float, b: float, operacao: str) -> float:
    # SEU CÓDIGO AQUI
    pass


def executar_calculadora():
    print("=== Calculadora ===")
    print("(Digite 'sair' para encerrar)\n")

    while True:
        # SEU CÓDIGO AQUI
        pass


# ─── Teste seu código ───
if __name__ == "__main__":
    # Teste direto da função calcular
    print(calcular(10, 3, "+"))   # 13.0
    print(calcular(10, 3, "/"))   # 3.333...

    try:
        calcular(10, 0, "/")
    except ZeroDivisionError as e:
        print(f"Capturado: {e}")

    try:
        calcular(10, 3, "%")
    except ValueError as e:
        print(f"Capturado: {e}")

    # Modo interativo
    # executar_calculadora()
