# ============================================================
#  🏆 DESAFIO — Sistema de Agenda de Contatos
#  Nível: Intermediário
#  Tema: Tudo do nível intermediário integrado
# ============================================================
#
#  Crie um sistema completo de AGENDA DE CONTATOS.
#
#  MENU PRINCIPAL:
#  ┌──────────────────────────────────────────┐
#  │  [1] Adicionar contato                   │
#  │  [2] Listar todos os contatos            │
#  │  [3] Buscar contato por nome             │
#  │  [4] Editar contato                      │
#  │  [5] Remover contato                     │
#  │  [6] Listar em ordem alfabética          │
#  │  [0] Sair                                │
#  └──────────────────────────────────────────┘
#
#  CADA CONTATO TEM: nome, telefone e email
#
#  ESTRUTURA DE DADOS (lista de dicionários):
#  contatos = [
#      {"nome": "Ana", "telefone": "11999...", "email": "..."},
#      {"nome": "João", ...},
#  ]
#
#  REQUISITOS TÉCNICOS:
#  - Cada funcionalidade em uma FUNÇÃO SEPARADA
#  - Busca case-insensitive (funciona com maiúsc/minúsc)
#  - Não permitir dois contatos com o MESMO NOME
#  - A listagem deve exibir os contatos NUMERADOS
#  - A listagem alfabética não deve alterar a lista original
#    (use sorted() com key=lambda c: c["nome"].lower())
#
#  BÔNUS:
#  - Salvar os contatos em um arquivo "agenda.txt" ao sair
#  - Carregar os contatos do arquivo ao iniciar o programa
#
# ============================================================

# SEU CÓDIGO AQUI
