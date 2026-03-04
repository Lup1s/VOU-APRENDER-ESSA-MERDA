# ============================================================
# EXERCÍCIO 07 — List Comprehensions
# Nível: Básico
# Tema: List, dict e set comprehensions com filtros
# ============================================================
#
# Resolva cada tarefa usando COMPREHENSIONS (não use for loops
# normais para construir listas/dicionários/conjuntos).
#
# REQUISITOS:
# 1. quadrados_pares(n) → lista com quadrados dos números pares de 0 a n
# 2. palavras_longas(lista, min_len) → lista de palavras com len >= min_len
#    em MAIÚSCULAS
# 3. inverter_dicionario(d) → inverte chaves e valores de um dicionário
# 4. frequencia_letras(texto) → dicionário com frequência de cada letra
#    (ignora espaços, converte para minúsculas)
# 5. sem_duplicatas(lista) → conjunto (set) com os valores únicos
# 6. matriz_transposta(matriz) → transpõe uma matriz 2D usando comprehension
#
# RESULTADO ESPERADO:
# >>> quadrados_pares(10)
# [0, 4, 16, 36, 64, 100]
# >>> palavras_longas(["gato", "elefante", "boi", "cachorro"], 5)
# ['ELEFANTE', 'CACHORRO']
# >>> inverter_dicionario({"a": 1, "b": 2})
# {1: "a", 2: "b"}
# >>> frequencia_letras("Ola mundo")
# {'o': 2, 'l': 1, 'a': 1, 'm': 1, 'u': 1, 'n': 1, 'd': 1}
#
# 💡 Dicas:
#   - List: [expr for x in iter if condicao]
#   - Dict:  {k: v for x in iter}
#   - Set:   {expr for x in iter}
#   - Para matriz transposta: use zip(*matriz)
# ============================================================

from typing import List, Dict, Set


def quadrados_pares(n: int) -> List[int]:
    # SEU CÓDIGO AQUI — use list comprehension!
    pass


def palavras_longas(lista: List[str], min_len: int) -> List[str]:
    # SEU CÓDIGO AQUI — use list comprehension!
    pass


def inverter_dicionario(d: dict) -> dict:
    # SEU CÓDIGO AQUI — use dict comprehension!
    pass


def frequencia_letras(texto: str) -> Dict[str, int]:
    # SEU CÓDIGO AQUI — use dict comprehension!
    # Dica: use texto.lower() e filtre espaços
    pass


def sem_duplicatas(lista: list) -> Set:
    # SEU CÓDIGO AQUI — use set comprehension!
    pass


def matriz_transposta(matriz: List[List]) -> List[List]:
    # SEU CÓDIGO AQUI — use list comprehension com zip(*matriz)
    pass


# ─── Teste seu código ───
if __name__ == "__main__":
    print("Quadrados pares até 10:", quadrados_pares(10))
    # [0, 4, 16, 36, 64, 100]

    frutas = ["maçã", "banana", "kiwi", "morango", "uva"]
    print("Palavras longas (min 5):", palavras_longas(frutas, 5))
    # ['BANANA', 'MORANGO']

    d = {"nome": "Ana", "cidade": "SP", "pais": "BR"}
    print("Dicionário invertido:", inverter_dicionario(d))

    print("Frequência:", frequencia_letras("Banana"))
    # {'b': 1, 'a': 3, 'n': 2}

    nums = [1, 2, 2, 3, 4, 4, 4, 5]
    print("Sem duplicatas:", sem_duplicatas(nums))

    matriz = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    print("Transposta:", matriz_transposta(matriz))
    # [[1, 4, 7], [2, 5, 8], [3, 6, 9]]
