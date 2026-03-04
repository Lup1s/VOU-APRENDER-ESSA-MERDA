# ============================================================
# EXERCÍCIO 09 — Datas e Sorteios
# Nível: Básico
# Tema: datetime, random — operações com tempo e aleatoriedade
# ============================================================
#
# Crie funções úteis usando os módulos datetime e random.
#
# REQUISITOS:
# 1. calcular_idade(data_nascimento_str) → recebe data no formato
#    "DD/MM/AAAA" e retorna a idade em anos
#
# 2. dias_ate_aniversario(data_nascimento_str) → retorna quantos dias
#    faltam para o próximo aniversário (0 se for hoje)
#
# 3. sortear_senha(tamanho) → gera uma senha aleatória com:
#    - Letras maiúsculas e minúsculas
#    - Dígitos
#    - Caracteres especiais: !@#$%
#    - Garante que tem ao menos 1 de cada tipo
#
# 4. sortear_time(nomes, tamanho) → divide uma lista de nomes
#    em dois times aleatórios de tamanho igual (ou o mais igual possível)
#    Retorna uma tupla (time_a, time_b)
#
# RESULTADO ESPERADO:
# >>> calcular_idade("15/06/1995")
# 29  (ou 30, dependendo da data atual)
# >>> dias_ate_aniversario("25/12/1990")
# (número de dias até 25/12 a partir de hoje)
# >>> len(sortear_senha(12))
# 12
#
# 💡 Dicas:
#   - from datetime import date, datetime
#   - import random
#   - date.today() — data atual
#   - datetime.strptime(s, "%d/%m/%Y").date() — converte string em data
#   - (hoje - nasc).days // 365 — anos aproximados
#   - random.shuffle(lista) — embaralha in-place
#   - random.choice(sequencia) — escolhe um elemento
# ============================================================

from datetime import date, datetime
import random
import string


def calcular_idade(data_nascimento_str: str) -> int:
    # SEU CÓDIGO AQUI
    pass


def dias_ate_aniversario(data_nascimento_str: str) -> int:
    # SEU CÓDIGO AQUI
    pass


def sortear_senha(tamanho: int = 12) -> str:
    # SEU CÓDIGO AQUI
    pass


def sortear_time(nomes: list, tamanho: int = None) -> tuple:
    # SEU CÓDIGO AQUI
    pass


# ─── Teste seu código ───
if __name__ == "__main__":
    # Testando idades
    print("Teste de idades:")
    datas = ["15/06/1995", "01/01/2000", "31/12/2010"]
    for data in datas:
        print(f"  {data} → {calcular_idade(data)} anos")

    print("\nDias até o aniversário:")
    for data in datas:
        dias = dias_ate_aniversario(data)
        print(f"  {data} → {dias} dias")

    print("\nSenhas geradas:")
    for _ in range(5):
        s = sortear_senha(12)
        print(f"  {s}")

    print("\nSorteio de times:")
    jogadores = ["Ana", "Bob", "Carlos", "Diana", "Eduardo",
                 "Flávia", "Gabriel", "Helena"]
    time_a, time_b = sortear_time(jogadores)
    print(f"  Time A: {time_a}")
    print(f"  Time B: {time_b}")
