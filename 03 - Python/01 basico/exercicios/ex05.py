# ============================================================
# EXERCÍCIO 05 — Diário em Arquivo .txt
# Nível: Básico
# Tema: Leitura e escrita de arquivos texto
# ============================================================
#
# Crie um sistema de diário pessoal que salva e lê entradas
# em um arquivo de texto.
#
# REQUISITOS:
# 1. Função adicionar_entrada(texto) — adiciona uma nova entrada
#    no arquivo "diario.txt" com:
#    - A data e hora atual no formato: [DD/MM/AAAA HH:MM]
#    - O texto da entrada
#    - Uma linha separadora: "---"
#    - IMPORTANTE: não apaga as entradas anteriores (modo "a")!
#
# 2. Função ler_diario() — lê e retorna TODO o conteúdo do diário
#    - Se o arquivo não existir, retorna "Diário vazio."
#
# 3. Função contar_entradas() — conta quantas entradas existem
#    (uma entrada = uma linha com "[")
#
# RESULTADO ESPERADO (diario.txt):
# [25/06/2025 09:30]
# Hoje aprendi sobre arquivos em Python!
# ---
# [25/06/2025 10:15]
# Completei o exercício 05.
# ---
#
# 💡 Dicas:
#   - Use open("diario.txt", "a") para adicionar sem apagar
#   - Use open("diario.txt", "r") para ler
#   - Trate FileNotFoundError para quando o arquivo não existe
#   - from datetime import datetime — use datetime.now().strftime(...)
# ============================================================

from datetime import datetime

ARQUIVO_DIARIO = "diario.txt"


def adicionar_entrada(texto: str):
    # SEU CÓDIGO AQUI
    pass


def ler_diario() -> str:
    # SEU CÓDIGO AQUI
    pass


def contar_entradas() -> int:
    # SEU CÓDIGO AQUI
    pass


# ─── Teste seu código ───
if __name__ == "__main__":
    adicionar_entrada("Hoje aprendi sobre arquivos em Python!")
    adicionar_entrada("Completei o exercício 05 com sucesso.")
    adicionar_entrada("Amanhã vou praticar JSON.")

    print("=== Meu Diário ===")
    print(ler_diario())

    n = contar_entradas()
    print(f"Total de entradas: {n}")
