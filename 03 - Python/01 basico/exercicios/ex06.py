# ============================================================
# EXERCÍCIO 06 — Agenda de Contatos em JSON
# Nível: Básico
# Tema: JSON — salvar, carregar, modificar dados
# ============================================================
#
# Crie uma agenda de contatos que persiste dados em JSON.
#
# REQUISITOS:
# 1. Função carregar_agenda() → retorna dict com os contatos
#    - Se o arquivo não existir, retorna {}
#
# 2. Função salvar_agenda(agenda) → salva o dicionário em "agenda.json"
#    com indentação de 2 espaços
#
# 3. Função adicionar_contato(nome, telefone, email="") → adiciona
#    o contato ao JSON. Se já existir, atualiza os dados.
#
# 4. Função buscar_contato(nome) → retorna o dict do contato
#    ou None se não encontrado
#
# 5. Função remover_contato(nome) → remove o contato
#    - Lança ValueError se não encontrado
#
# 6. Função listar_contatos() → imprime todos os contatos
#    formatados
#
# RESULTADO ESPERADO (agenda.json):
# {
#   "Ana": {"telefone": "11 99999-1111", "email": "ana@email.com"},
#   "Bob": {"telefone": "21 88888-2222", "email": ""}
# }
#
# 💡 Dicas:
#   - import json — json.load() para ler, json.dump() para escrever
#   - Use ensure_ascii=False e indent=2 no json.dump
#   - Trate FileNotFoundError e json.JSONDecodeError
# ============================================================

import json

ARQUIVO_AGENDA = "agenda.json"


def carregar_agenda() -> dict:
    # SEU CÓDIGO AQUI
    pass


def salvar_agenda(agenda: dict):
    # SEU CÓDIGO AQUI
    pass


def adicionar_contato(nome: str, telefone: str, email: str = ""):
    # SEU CÓDIGO AQUI
    pass


def buscar_contato(nome: str) -> dict | None:
    # SEU CÓDIGO AQUI
    pass


def remover_contato(nome: str):
    # SEU CÓDIGO AQUI
    pass


def listar_contatos():
    # SEU CÓDIGO AQUI
    pass


# ─── Teste seu código ───
if __name__ == "__main__":
    adicionar_contato("Ana", "11 99999-1111", "ana@email.com")
    adicionar_contato("Bob", "21 88888-2222")
    adicionar_contato("Carlos", "31 77777-3333", "carlos@email.com")

    print("=== Agenda de Contatos ===")
    listar_contatos()

    print("\nBuscando 'Ana':", buscar_contato("Ana"))
    print("Buscando 'Zé':", buscar_contato("Zé"))

    adicionar_contato("Bob", "21 88888-9999", "bob@email.com")  # atualiza Bob
    print("\nBob atualizado:", buscar_contato("Bob"))

    remover_contato("Carlos")
    print("\nApós remover Carlos:")
    listar_contatos()

    try:
        remover_contato("Ninguém")
    except ValueError as e:
        print(f"\nErro esperado: {e}")
