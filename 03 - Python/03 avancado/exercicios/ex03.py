# ============================================================
# EXERCÍCIO 03 — itertools: Combinatória e Pipelines
# Nível: Avançado
# Tema: itertools — combinations, permutations, groupby, chain...
# ============================================================
#
# Resolva problemas usando exclusivamente itertools.
#
# REQUISITOS:
# 1. Gerador de senhas fortes:
#    - gerar_combinacoes(chars, tamanho) — usa itertools.product
#    - Retorna as primeiras N senhas possíveis de 'tamanho' chars
#
# 2. Analisador de dados:
#    - agrupar_e_contar(registros, chave) — usa groupby para contar
#      ocorrências por chave (como um pivot table simples)
#
# 3. Janela deslizante:
#    - janela(iteravel, tamanho) — gera sublistas de 'tamanho'
#      elementos consecutivos (sliding window)
#    - Ex: janela([1,2,3,4,5], 3) → (1,2,3), (2,3,4), (3,4,5)
#
# 4. Placar de torneio:
#    - gerar_confrontos(times) — usa combinations para gerar
#      todos os jogos possíveis em um torneio round-robin
#    - total_confrontos(n_times) — fórmula: n*(n-1)/2
#
# 5. Pipeline de transformação:
#    - Encadeie: filter → map → take → aggregate
#    - Sem criar listas intermediárias (use generators e itertools)
#
# RESULTADO ESPERADO:
# >>> list(janela([1,2,3,4,5], 3))
# [(1,2,3), (2,3,4), (3,4,5)]
# >>> gerar_confrontos(["A","B","C"])
# [("A","B"), ("A","C"), ("B","C")]
#
# 💡 Dicas:
#   - import itertools — use: product, combinations, permutations,
#     groupby, chain, islice, takewhile, dropwhile, accumulate
#   - Para janela deslizante: use zip com múltiplos islice
#   - groupby requer ordenação prévia por chave!
# ============================================================

import itertools
from typing import Generator, List, Tuple, Dict, Any, Iterable


def gerar_combinacoes(chars: str, tamanho: int,
                      limite: int = 20) -> List[str]:
    """Gera as primeiras 'limite' combinações de 'tamanho' chars."""
    # SEU CÓDIGO AQUI — use itertools.product e islice
    pass


def agrupar_e_contar(registros: List[Dict], chave: str) -> Dict[str, int]:
    """Agrupa registros por 'chave' e conta ocorrências."""
    # SEU CÓDIGO AQUI — use sorted() + groupby
    pass


def janela(iteravel: Iterable, tamanho: int) -> Generator[Tuple, None, None]:
    """Janela deslizante de tamanho fixo."""
    # SEU CÓDIGO AQUI — use islice e zip
    # Dica: iters = [islice(iteravel, i, None) for i in range(tamanho)]
    pass


def gerar_confrontos(times: List[str]) -> List[Tuple[str, str]]:
    """Gera todos os confrontos de um torneio round-robin."""
    # SEU CÓDIGO AQUI — use combinations
    pass


def total_confrontos(n_times: int) -> int:
    """Calcula total de jogos sem gerar os confrontos."""
    # SEU CÓDIGO AQUI — fórmula matemática n*(n-1)//2
    pass


def pipeline_numeros(numeros: Iterable[int],
                     minimo: int,
                     potencia: int,
                     quantidade: int) -> int:
    """
    Pipeline: filtra >= minimo, eleva à potencia,
    pega os primeiros 'quantidade', soma tudo.
    Sem listas intermediárias!
    """
    # SEU CÓDIGO AQUI — use filter, map, islice e sum, TUDO aninhado
    pass


# ─── Teste seu código ───
if __name__ == "__main__":
    print("=== Combinações (produto cartesiano) ===")
    combos = gerar_combinacoes("abc", 2, limite=10)
    print(f"Primeiras 10 combinações de 'abc' (tamanho 2):")
    print(combos)

    print("\n=== Agrupamento ===")
    vendas = [
        {"vendedor": "Ana",    "valor": 100},
        {"vendedor": "Bob",    "valor": 200},
        {"vendedor": "Ana",    "valor": 300},
        {"vendedor": "Carlos", "valor": 150},
        {"vendedor": "Bob",    "valor": 250},
        {"vendedor": "Ana",    "valor": 180},
    ]
    contagem = agrupar_e_contar(vendas, "vendedor")
    for vendedor, total in sorted(contagem.items()):
        print(f"  {vendedor}: {total} vendas")

    print("\n=== Janela Deslizante ===")
    dados = [10, 20, 30, 40, 50, 60]
    for w in janela(dados, 3):
        media = sum(w) / len(w)
        print(f"  Janela {w} → média {media:.1f}")

    print("\n=== Torneio Round-Robin ===")
    times = ["Flamengo", "Palmeiras", "Corinthians", "Santos"]
    confrontos = gerar_confrontos(times)
    print(f"Total de jogos: {len(confrontos)} (fórmula: {total_confrontos(4)})")
    for jogo in confrontos:
        print(f"  {jogo[0]} × {jogo[1]}")

    print("\n=== Pipeline sem listas intermediárias ===")
    import random
    random.seed(42)
    numeros = (random.randint(1, 100) for _ in range(1000))
    resultado = pipeline_numeros(numeros, minimo=50, potencia=2, quantidade=10)
    print(f"Soma dos 10 primeiros quadrados >= 50: {resultado}")

    print("\n=== Bônus: accumulate (soma cumulativa) ===")
    import itertools
    valores = [100, 200, -50, 300, -100, 400]
    saldo = list(itertools.accumulate(valores))
    print(f"Transações: {valores}")
    print(f"Saldo:      {saldo}")
