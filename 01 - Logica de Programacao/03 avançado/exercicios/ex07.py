# ============================================================
#  EXERCÍCIO 07 — Map, Filter e Reduce na Prática
#  Nível: Avançado
#  Tema: Funções de ordem superior, lambda, list comprehension
# ============================================================
#
#  Use a lista abaixo (NÃO a altere):

produtos = [
    {"nome": "Notebook",  "preco": 3500.00, "categoria": "eletronicos"},
    {"nome": "Mouse",     "preco":   89.90, "categoria": "eletronicos"},
    {"nome": "Cadeira",   "preco":  799.00, "categoria": "moveis"},
    {"nome": "Mesa",      "preco":  450.00, "categoria": "moveis"},
    {"nome": "Teclado",   "preco":  150.00, "categoria": "eletronicos"},
    {"nome": "Lampada",   "preco":   25.00, "categoria": "casa"},
    {"nome": "Monitor",   "preco": 1200.00, "categoria": "eletronicos"},
]

#
#  Resolva os 6 itens abaixo usando MAP, FILTER e REDUCE
#  (ou list comprehensions equivalentes):
#
#  1. Liste apenas os produtos da categoria "eletronicos"
#
#  2. Liste os NOMES de todos os produtos com
#     preço acima de R$ 200
#
#  3. Aplique um DESCONTO DE 10% em todos os eletrônicos
#     e exiba os novos preços (não altere a lista original)
#
#  4. Calcule o VALOR TOTAL de todos os produtos somados
#     (use reduce para este)
#
#  5. Encontre o PRODUTO MAIS CARO
#
#  6. Ordene os produtos por PREÇO (menor → maior)
#     usando sorted() com o parâmetro key=
#
#  💡 Dicas:
#     filter(lambda p: p["categoria"] == "eletronicos", produtos)
#     map(lambda p: p["nome"], produtos)
#     from functools import reduce
#     reduce(lambda acc, p: acc + p["preco"], produtos, 0)
#     sorted(produtos, key=lambda p: p["preco"])
#
# ============================================================

# SEU CÓDIGO AQUI (a lista 'produtos' já está definida acima)
