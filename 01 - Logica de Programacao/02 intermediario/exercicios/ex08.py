# ============================================================
#  EXERCÍCIO 08 — Lista de Compras Interativa
#  Nível: Intermediário
#  Tema: Listas, while True, break, menu de opções, funções
# ============================================================
#
#  Crie uma LISTA DE COMPRAS INTERATIVA com o menu abaixo:
#
#  ┌──────────────────────────────┐
#  │  [1] Adicionar item          │
#  │  [2] Remover item (por nome) │
#  │  [3] Ver lista completa      │
#  │  [4] Verificar se item está  │
#  │  [5] Limpar lista            │
#  │  [0] Sair                    │
#  └──────────────────────────────┘
#
#  REQUISITOS OBRIGATÓRIOS:
#  - Não permitir adicionar itens em branco
#  - Não permitir adicionar o mesmo item duas vezes
#    (verifique antes de adicionar — case-insensitive)
#  - Avisar quando tentar remover item que não existe
#  - Cada funcionalidade deve ser uma FUNÇÃO SEPARADA:
#    adicionar_item(lista, item)
#    remover_item(lista, item)
#    ver_lista(lista)
#    verificar_item(lista, item)
#    limpar_lista(lista)
#
#  💡 Dica: Para case-insensitive, normalize com .lower()
#     antes de comparar.
#     Ex: if item.lower() in [i.lower() for i in lista]:
#
#  💡 Dica: A lista de compras começa vazia: lista = []
#     Passe ela como parâmetro para cada função.
#
# ============================================================

# SEU CÓDIGO AQUI
