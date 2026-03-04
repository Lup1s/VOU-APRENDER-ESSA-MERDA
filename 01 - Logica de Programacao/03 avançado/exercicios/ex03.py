# ============================================================
#  EXERCÍCIO 03 — Soma Recursiva de Lista
#  Nível: Avançado
#  Tema: Recursão com listas, fatiamento
# ============================================================
#
#  Implemente soma_lista(lista) que soma todos os elementos
#  usando APENAS RECURSÃO (sem sum(), sem loops).
#
#  RACIOCÍNIO RECURSIVO (pense assim antes de codificar):
#  - A soma de uma lista VAZIA é 0           ← caso base
#  - A soma de uma lista não-vazia é:
#    primeiro elemento + soma do resto       ← caso recursivo
#
#  Exemplo:
#    soma_lista([1, 2, 3, 4])
#    = 1 + soma_lista([2, 3, 4])
#    = 1 + 2 + soma_lista([3, 4])
#    = 1 + 2 + 3 + soma_lista([4])
#    = 1 + 2 + 3 + 4 + soma_lista([])
#    = 1 + 2 + 3 + 4 + 0
#    = 10
#
#  Teste com:
#    soma_lista([])           → 0
#    soma_lista([5])          → 5
#    soma_lista([1,2,3,4,5])  → 15
#    soma_lista([10,-3,7,2])  → 16
#
#  💡 Dica de fatiamento:
#     lista[0]   → primeiro elemento
#     lista[1:]  → todos os elementos menos o primeiro
#
#  BÔNUS: implemente também maximo_lista(lista) que
#  encontra o maior elemento usando RECURSÃO.
#  Lógica: o máximo de uma lista é o maior entre
#  o primeiro elemento e o máximo do restante.
#
# ============================================================

# SEU CÓDIGO AQUI
