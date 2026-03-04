# ============================================================
#  EXERCÍCIO 04 — Busca Binária do Zero
#  Nível: Avançado
#  Tema: Busca binária, lógica iterativa, contagem de passos
# ============================================================
#
#  Implemente busca_binaria(lista, alvo) do ZERO
#  (sem usar bibliotecas ou funções prontas de busca).
#
#  COMO FUNCIONA A BUSCA BINÁRIA:
#  1. Olha para o elemento do MEIO da lista
#  2. Se for o alvo → encontrou!
#  3. Se o alvo for MENOR → descarta a metade direita
#  4. Se o alvo for MAIOR → descarta a metade esquerda
#  5. Repete até encontrar ou a lista ficar vazia
#
#  REQUISITOS:
#  1. Verificar no início se a lista está ORDENADA.
#     Se não estiver, exibir aviso (a busca binária
#     só funciona em listas ordenadas)
#
#  2. Retornar uma TUPLA: (índice, comparações)
#     - índice = posição onde encontrou, ou -1 se não achou
#     - comparações = quantas comparações foram feitas
#
#  3. Implementar também busca_linear(lista, alvo) para
#     comparar
#
#  4. Testar com uma lista de 100 elementos ordenados
#     e comparar o número de comparações no PIOR CASO
#
#  Saída esperada:
#  ┌──────────────────────────────────────────────────┐
#  │ Busca pelo número 73 na lista de 0 a 99:         │
#  │ Busca Linear:  índice=73, comparações=74         │
#  │ Busca Binária: índice=73, comparações=7          │
#  └──────────────────────────────────────────────────┘
#
#  💡 Dica: Use três variáveis: esquerda = 0,
#     direita = len(lista) - 1, e calcule
#     meio = (esquerda + direita) // 2
#
# ============================================================

# SEU CÓDIGO AQUI
