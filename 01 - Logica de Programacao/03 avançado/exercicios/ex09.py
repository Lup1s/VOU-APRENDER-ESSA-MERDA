# ============================================================
#  EXERCÍCIO 09 — Busca e Ordenação Combinadas
#  Nível: Avançado
#  Tema: Todos os algoritmos juntos, tomada de decisão
# ============================================================
#
#  Crie um sistema de BIBLIOTECA DE LIVROS.
#
#  ESTRUTURA DE CADA LIVRO:
#  {"titulo": "...", "autor": "...", "ano": 2020}
#
#  Adicione pelo menos 20 livros na lista (pode inventar).
#
#  IMPLEMENTE DO ZERO (sem sorted() ou sort()):
#
#  1. buscar_por_titulo(livros, titulo)
#     → busca LINEAR (case-insensitive)
#     → retorna o livro encontrado ou None
#
#  2. buscar_por_ano(livros, ano)
#     → busca BINÁRIA
#     → ATENÇÃO: a lista precisa estar ORDENADA por ano!
#     → retorna o livro ou None
#
#  3. ordenar_por_titulo(livros)
#     → implementar usando SELECTION SORT
#     → comparar strings: "abc" < "xyz" funciona em Python
#
#  4. ordenar_por_ano(livros)
#     → implementar usando BUBBLE SORT
#
#  MENU INTERATIVO com as opções acima.
#
#  REFLEXÃO (escreva como comentário no código):
#  Para uma biblioteca com 10 MILHÕES de livros,
#  qual busca seria mais eficiente? Justifique
#  usando o conceito de Big O (O(n) vs O(log n)).
#
#  💡 Dica para ordenar dicionários:
#     No Selection Sort, compare livros[i]["ano"] com
#     livros[j]["ano"] para encontrar o mínimo.
#
# ============================================================

# SEU CÓDIGO AQUI
