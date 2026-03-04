# ============================================================
#  EXERCÍCIO 02 — Fibonacci Recursivo e Iterativo
#  Nível: Avançado
#  Tema: Recursão, loops, comparação de desempenho
# ============================================================
#
#  Implemente a sequência de Fibonacci de DUAS formas:
#
#  Sequência: 0, 1, 1, 2, 3, 5, 8, 13, 21, 34, ...
#  Regra: fib(n) = fib(n-1) + fib(n-2)
#  Casos base: fib(0) = 0 e fib(1) = 1
#
#  1. fibonacci_recursivo(n)  → usando recursão
#  2. fibonacci_iterativo(n)  → usando um loop
#
#  TAREFAS:
#  a) Exiba os primeiros 15 números usando CADA versão
#
#  b) Use o módulo time para medir o tempo de execução
#     de CADA versão para n = 35:
#     import time
#     inicio = time.time()
#     resultado = fibonacci_recursivo(35)
#     fim = time.time()
#     print(f"Tempo: {fim - inicio:.6f} segundos")
#
#  c) Escreva um COMENTÁRIO no código explicando por que
#     uma versão é muito mais rápida que a outra.
#     (pense em quantas vezes cada função é chamada)
#
#  💡 Dica: A versão recursiva simples é MUITO lenta
#     para n grande porque recalcula os mesmos valores
#     muitas vezes. Tente visualizar isso.
#
# ============================================================

# SEU CÓDIGO AQUI
