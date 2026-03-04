# ============================================================
#  EXERCÍCIO 06 — Selection Sort e Comparação
#  Nível: Avançado
#  Tema: Selection Sort, comparação de algoritmos, time
# ============================================================
#
#  PARTE 1 — Implemente o SELECTION SORT do zero.
#
#  COMO FUNCIONA O SELECTION SORT:
#  - A cada passagem, encontra o MENOR elemento
#    no restante da lista
#  - Coloca esse menor elemento na posição correta
#  - Repete para a próxima posição
#
#  Exemplo visual:
#  [64, 25, 12, 22, 11]
#  → acha o menor (11) → troca com posição 0 → [11, 25, 12, 22, 64]
#  → acha o menor (12) → troca com posição 1 → [11, 12, 25, 22, 64]
#  → e assim por diante...
#
#  PARTE 2 — Comparação de desempenho:
#  1. Gere uma lista de 500 números aleatórios:
#     import random
#     lista = random.sample(range(1000), 500)
#
#  2. Ordene a MESMA lista com 3 algoritmos:
#     - Bubble Sort (do ex05)
#     - Selection Sort (deste exercício)
#     - sorted() nativo do Python
#
#  3. Para cada um, meça:
#     - Tempo de execução com time.time()
#     - Número de TROCAS ou COMPARAÇÕES realizadas
#       (adicione um contador nos seus algoritmos)
#
#  4. Exiba uma tabela comparativa:
#  ┌──────────────────┬───────────┬─────────────┐
#  │ Algoritmo        │ Tempo (s) │ Comparações │
#  ├──────────────────┼───────────┼─────────────┤
#  │ Bubble Sort      │ 0.xxxxx   │ XXXXXX      │
#  │ Selection Sort   │ 0.xxxxx   │ XXXXXX      │
#  │ sorted() nativo  │ 0.000xx   │ N/A         │
#  └──────────────────┴───────────┴─────────────┘
#
#  ⚠️ Atenção: use uma CÓPIA da lista para cada algoritmo!
#     copia = lista.copy()
#
# ============================================================

# SEU CÓDIGO AQUI
