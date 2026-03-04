# ============================================================
#  EXERCÍCIO 08 — Fibonacci com Memoização
#  Nível: Avançado
#  Tema: Memoização, dicionários, recursão otimizada
# ============================================================
#
#  Implemente Fibonacci de 3 formas e compare o desempenho.
#
#  VERSÃO 1 — Recursiva simples (já fez no ex02):
#  def fibonacci_simples(n): ...
#
#  VERSÃO 2 — Com memoização manual (dicionário):
#  def fibonacci_memo(n, memo={}):
#      # Antes de calcular, verifique se já está no memo
#      # Se estiver, retorne direto sem recalcular
#      # Se não estiver, calcule, SALVE no memo, e retorne
#
#  VERSÃO 3 — Com @cache do Python:
#  from functools import cache
#  @cache
#  def fibonacci_cache(n): ...
#
#  TAREFAS:
#  1. Para cada versão, adicione um CONTADOR GLOBAL
#     que incrementa a cada chamada da função recursiva
#
#  2. Compare as 3 versões para n = 35 e preencha a tabela:
#
#  ┌─────────────────────┬───────────┬──────────────────────┐
#  │ Versão              │ Tempo (s) │ Chamadas recursivas  │
#  ├─────────────────────┼───────────┼──────────────────────┤
#  │ Recursiva simples   │ 0.xxxxx   │ ~29.860.703          │
#  │ Com memo manual     │ 0.00001   │ 67                   │
#  │ Com @cache          │ 0.00001   │ 67                   │
#  └─────────────────────┴───────────┴──────────────────────┘
#
#  💡 Dica para o contador global:
#     chamadas = 0
#     def fibonacci_simples(n):
#         global chamadas
#         chamadas += 1
#         ...
#     Resete chamadas = 0 antes de cada teste.
#
#  💡 Por que a memoização é tão mais rápida?
#     Escreva a resposta como um comentário no seu código.
#
# ============================================================

# SEU CÓDIGO AQUI
