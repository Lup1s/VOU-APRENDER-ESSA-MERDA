# ============================================================
#  EXERCÍCIO 05 — Bubble Sort com Visualização
#  Nível: Avançado
#  Tema: Bubble Sort, loops aninhados, impressão de estado
# ============================================================
#
#  Implemente o BUBBLE SORT e adicione visualização
#  mostrando a lista após CADA TROCA.
#
#  COMO FUNCIONA O BUBBLE SORT:
#  - Percorre a lista comparando pares adjacentes
#  - Se estiver na ordem errada, TROCA os dois
#  - Repete até não haver mais trocas
#  - Os maiores valores "sobem" para o final como bolhas
#
#  Saída esperada:
#  ┌──────────────────────────────────────────────────┐
#  │ Lista inicial: [5, 3, 1, 4, 2]                   │
#  │                                                  │
#  │ --- Passagem 1 ---                               │
#  │ Comparando 5 e 3 → TROCOU:  [3, 5, 1, 4, 2]    │
#  │ Comparando 5 e 1 → TROCOU:  [3, 1, 5, 4, 2]    │
#  │ Comparando 5 e 4 → TROCOU:  [3, 1, 4, 5, 2]    │
#  │ Comparando 5 e 2 → TROCOU:  [3, 1, 4, 2, 5]    │
#  │ ...                                              │
#  │ Lista final: [1, 2, 3, 4, 5]                    │
#  │ Total de trocas: X                               │
#  └──────────────────────────────────────────────────┘
#
#  💡 Dica para a troca em Python:
#     lista[j], lista[j+1] = lista[j+1], lista[j]
#     (troca simultânea sem precisar de variável temporária!)
#
#  BÔNUS: versão otimizada que PARA CEDO se uma passagem
#  completa não realizou nenhuma troca (a lista já está
#  ordenada antes de terminar todas as passagens).
#
# ============================================================

# SEU CÓDIGO AQUI
