# ============================================================
#  EXERCÍCIO 02 — Triângulos de Estrelas
#  Nível: Intermediário
#  Tema: Loops aninhados, range() com diferentes parâmetros
# ============================================================
#
#  Crie um programa que peça ao usuário o TAMANHO (N)
#  e exiba os 4 padrões de triângulos abaixo.
#
#  Para N = 5:
#
#  Padrão 1 — crescente:     Padrão 2 — decrescente:
#  *                         *****
#  **                        ****
#  ***                       ***
#  ****                      **
#  *****                     *
#
#  Padrão 3 — pirâmide:      Padrão 4 — pirâmide invertida:
#      *                     *********
#     ***                     *******
#    *****                     *****
#   *******                     ***
#  *********                     *
#
#  💡 Dica para a pirâmide:
#     - Linha i (começando em 0) tem (2*i + 1) estrelas
#     - e (N - i - 1) espaços antes das estrelas
#     - Use: print(" " * espacos + "*" * estrelas)
#
#  💡 Dica para a pirâmide invertida:
#     - É a pirâmide de trás pra frente
#     - Use range(N-1, -1, -1) para contar ao contrário
#
# ============================================================

# SEU CÓDIGO AQUI
