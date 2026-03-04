# ============================================================
# EXERCÍCIO 06 — Generators: Primos, Fibonacci, Lotes
# Nível: Intermediário
# Tema: yield, next(), generator expressions, StopIteration
# ============================================================
#
# Crie generators úteis que produzem valores sob demanda.
#
# REQUISITOS:
# 1. gerar_primos(limite) — generator que produz números primos
#    de 2 até limite (inclusive)
#
# 2. fibonacci_infinito() — generator INFINITO da sequência
#    de Fibonacci (não tem limite!)
#
# 3. em_lotes(iteravel, tamanho) — divide qualquer iterável
#    em sublistas de tamanho tamanho
#    Ex: em_lotes([1..9], 3) → [1,2,3], [4,5,6], [7,8,9]
#
# 4. ler_arquivo_linhas(caminho) — generator que lê um arquivo
#    LINHA POR LINHA sem carregar tudo na memória
#    Filtra linhas vazias e remove espaços das bordas
#
# 5. Função usar_geradores() que demonstra:
#    - Usar islice para pegar os primeiros N de um generator infinito
#    - Comparar uso de memória: lista vs generator
#
# RESULTADO ESPERADO:
# >>> list(gerar_primos(30))
# [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
# >>> list(em_lotes("ABCDEFG", 3))
# [['A', 'B', 'C'], ['D', 'E', 'F'], ['G']]
#
# 💡 Dicas:
#   - use "yield valor" dentro de um for/while para criar generator
#   - from itertools import islice — pega N primeiros de generator
#   - Para verificar primo: todos os divisores de 2 até sqrt(n)
#   - Para em_lotes: acumule itens e yield quando atingir tamanho
# ============================================================

from itertools import islice
from typing import Generator, Iterator, Any, List


def gerar_primos(limite: int) -> Generator[int, None, None]:
    # SEU CÓDIGO AQUI
    pass


def fibonacci_infinito() -> Generator[int, None, None]:
    # SEU CÓDIGO AQUI — use while True: com yield
    pass


def em_lotes(iteravel, tamanho: int) -> Generator[list, None, None]:
    # SEU CÓDIGO AQUI
    pass


def ler_arquivo_linhas(caminho: str) -> Generator[str, None, None]:
    # SEU CÓDIGO AQUI
    pass


# ─── Teste seu código ───
if __name__ == "__main__":
    print("=== Primos até 50 ===")
    primos = list(gerar_primos(50))
    print(primos)

    print("\n=== Fibonacci (primeiros 15) ===")
    fib_gen = fibonacci_infinito()
    primeiros_15 = list(islice(fib_gen, 15))
    print(primeiros_15)

    print("\n=== Em lotes ===")
    lista = list(range(1, 10))
    for lote in em_lotes(lista, 3):
        print(f"  Lote: {lote}")

    texto = "ABCDEFGHIJ"
    lotes_texto = list(em_lotes(texto, 4))
    print(f"  Letras em lotes de 4: {lotes_texto}")

    print("\n=== Leitura de arquivo linha a linha ===")
    # Cria um arquivo de teste
    with open("teste_linhas.txt", "w") as f:
        f.write("Linha 1\n\nLinha 3\n   \nLinha 5\nLinha 6\n")

    for linha in ler_arquivo_linhas("teste_linhas.txt"):
        print(f"  [{linha}]")

    print("\n=== Memória: lista vs generator ===")
    import sys
    n = 100_000
    como_lista = [x**2 for x in range(n)]
    como_gen   = (x**2 for x in range(n))
    print(f"  Lista:     {sys.getsizeof(como_lista):>10} bytes")
    print(f"  Generator: {sys.getsizeof(como_gen):>10} bytes")
    print(f"  Redução: {sys.getsizeof(como_lista) / sys.getsizeof(como_gen):.0f}x menos memória!")

    print("\n=== Generator pipeline ===")
    # Pipeline: filtrar primos de 1-100, pegar lotes de 4
    primos_100 = gerar_primos(100)
    for lote in em_lotes(primos_100, 4):
        print(f"  {lote}")
