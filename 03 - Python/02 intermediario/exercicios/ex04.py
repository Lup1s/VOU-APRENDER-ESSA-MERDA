# ============================================================
# EXERCÍCIO 04 — Relatório CSV de Notas
# Nível: Intermediário
# Tema: csv.reader, csv.DictReader, csv.writer, csv.DictWriter
# ============================================================
#
# Crie um sistema de gerenciamento de notas que usa CSV
# para persistência de dados.
#
# REQUISITOS:
# 1. Função gerar_csv(nome_arquivo, alunos) — cria um CSV com:
#    - Colunas: nome, nota1, nota2, nota3
#    - Usa csv.DictWriter
#
# 2. Função calcular_medias(nome_arquivo) — lê o CSV e retorna
#    uma lista de dicionários com:
#    - nome, nota1, nota2, nota3, media, situacao
#    - situacao: "Aprovado" (media >= 7), "Recuperação" (5 <= media < 7),
#                "Reprovado" (media < 5)
#
# 3. Função gerar_relatorio(nome_arquivo) — imprime uma tabela
#    formatada com as notas e situações
#
# 4. Função exportar_aprovados(entrada, saida) — cria um novo CSV
#    apenas com os alunos aprovados
#
# RESULTADO ESPERADO:
# Nome              N1    N2    N3    Média  Situação
# ─────────────────────────────────────────────────
# Ana Silva         8.0   7.5   9.0   8.17   Aprovado
# Bob Santos        5.5   6.0   4.5   5.33   Recuperação
# Carlos Lima       3.0   4.0   2.5   3.17   Reprovado
#
# 💡 Dicas:
#   - Ao ler CSV, notas vêm como strings → converta com float()
#   - csv.DictReader acessa colunas pelo nome
#   - Use open("arquivo.csv", "w", newline="", encoding="utf-8")
#   - newline="" é OBRIGATÓRIO para evitar linhas duplas no Windows
# ============================================================

import csv
from typing import List, Dict


ALUNOS_TESTE = [
    {"nome": "Ana Silva",   "nota1": 8.0, "nota2": 7.5, "nota3": 9.0},
    {"nome": "Bob Santos",  "nota1": 5.5, "nota2": 6.0, "nota3": 4.5},
    {"nome": "Carlos Lima", "nota1": 3.0, "nota2": 4.0, "nota3": 2.5},
    {"nome": "Diana Costa", "nota1": 9.5, "nota2": 8.5, "nota3": 10.0},
    {"nome": "Eduardo Paz", "nota1": 7.0, "nota2": 6.5, "nota3": 7.5},
    {"nome": "Flávia Melo", "nota1": 4.5, "nota2": 4.0, "nota3": 5.0},
]


def gerar_csv(nome_arquivo: str, alunos: List[Dict]):
    # SEU CÓDIGO AQUI
    pass


def calcular_medias(nome_arquivo: str) -> List[Dict]:
    # SEU CÓDIGO AQUI
    pass


def gerar_relatorio(nome_arquivo: str):
    # SEU CÓDIGO AQUI
    pass


def exportar_aprovados(entrada: str, saida: str):
    # SEU CÓDIGO AQUI
    pass


# ─── Teste seu código ───
if __name__ == "__main__":
    # Gera o CSV de entrada
    gerar_csv("notas.csv", ALUNOS_TESTE)
    print("✅ Arquivo notas.csv criado.\n")

    # Mostra o relatório
    print("=== RELATÓRIO DE NOTAS ===\n")
    gerar_relatorio("notas.csv")

    # Exporta aprovados
    exportar_aprovados("notas.csv", "aprovados.csv")
    print("\n✅ Arquivo aprovados.csv criado.")

    # Verifica o CSV de aprovados
    print("\n=== APROVADOS ===\n")
    gerar_relatorio("aprovados.csv")
