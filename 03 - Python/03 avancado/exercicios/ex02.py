# ============================================================
# EXERCÍCIO 02 — functools: partial, lru_cache, reduce
# Nível: Avançado
# Tema: functools — ferramentas avançadas de funções
# ============================================================
#
# Crie um sistema de processamento de dados usando functools.
#
# REQUISITOS:
# 1. Usando @lru_cache:
#    - fatorial(n) — cálculo recursivo com cache
#    - numero_primo(n) — verificar primo com cache
#    - Mostre quantas chamadas economizadas com cache_info()
#
# 2. Usando partial:
#    - Crie uma função potencia(base, expoente) genérica
#    - A partir dela crie: quadrado, cubo, raiz_quadrada
#    - Crie uma função formatar_moeda(valor, simbolo, decimais)
#    - Gere variantes: em_reais, em_dolares, em_euros
#
# 3. Usando reduce:
#    - Crie flatten(lista_aninhada) — achata uma lista de listas
#    - Crie composicao(*funcoes) — retorna a composição f(g(h(x)))
#    - Crie produto_cartesiano_tamanho(*listas) — tamanho do produto
#
# 4. Usando total_ordering:
#    - Crie a classe Temperatura com Celsius e operadores < <= > >=
#    - A partir de apenas __lt__ e __eq__, o @total_ordering gera o resto
#
# RESULTADO ESPERADO:
# >>> quadrado(5)
# 25.0
# >>> em_reais(1500)
# 'R$ 1.500,00'
# >>> composicao(str, lambda x: x*2, int)("5")
# '10'
# >>> flatten([[1,2],[3,[4,5]]])
# [1, 2, 3, 4, 5]
#
# 💡 Dicas:
#   - from functools import lru_cache, partial, reduce, total_ordering
#   - lru_cache.cache_info() → retorna hits, misses, maxsize, currsize
#   - Para flatten com reduce: lambda acc, x: acc + x (concatena listas)
#   - @total_ordering precisa de __eq__ e pelo menos um de __lt/le/gt/ge__
# ============================================================

from functools import lru_cache, partial, reduce, total_ordering
from typing import List, Callable, Any


# ─── 1. lru_cache ────────────────────────────────────────────

@lru_cache(maxsize=256)
def fatorial(n: int) -> int:
    # SEU CÓDIGO AQUI
    pass


@lru_cache(maxsize=1024)
def numero_primo(n: int) -> bool:
    # SEU CÓDIGO AQUI
    pass


# ─── 2. partial ──────────────────────────────────────────────

def potencia(base: float, expoente: float) -> float:
    return base ** expoente


# SEU CÓDIGO AQUI — crie quadrado, cubo, raiz_quadrada com partial
# quadrado = partial(...)
# cubo = partial(...)
# raiz_quadrada = partial(...)


def formatar_moeda(valor: float, simbolo: str = "R$",
                   decimais: int = 2, separador_milhar: str = ".") -> str:
    # SEU CÓDIGO AQUI
    # Exemplo: formatar_moeda(1500, "R$", 2) → "R$ 1.500,00"
    pass


# SEU CÓDIGO AQUI — crie em_reais, em_dolares, em_euros com partial


# ─── 3. reduce ───────────────────────────────────────────────

def flatten(lista: list) -> list:
    """Achata uma lista aninhada (apenas 1 nível de aninhamento)."""
    # SEU CÓDIGO AQUI — use reduce
    pass


def composicao(*funcoes: Callable) -> Callable:
    """Compõe funções da direita para a esquerda: f(g(h(x)))"""
    # SEU CÓDIGO AQUI — use reduce
    pass


def tamanho_produto_cartesiano(*listas: list) -> int:
    """Retorna o tamanho do produto cartesiano sem gerá-lo."""
    # SEU CÓDIGO AQUI — multiplique os tamanhos com reduce
    pass


# ─── 4. total_ordering ───────────────────────────────────────

@total_ordering
class Temperatura:
    def __init__(self, celsius: float):
        self.celsius = celsius

    @property
    def fahrenheit(self) -> float:
        return self.celsius * 9 / 5 + 32

    @property
    def kelvin(self) -> float:
        return self.celsius + 273.15

    def __eq__(self, outro: object) -> bool:
        # SEU CÓDIGO AQUI
        pass

    def __lt__(self, outro: "Temperatura") -> bool:
        # SEU CÓDIGO AQUI
        pass

    def __repr__(self) -> str:
        return f"Temperatura({self.celsius}°C)"


# ─── Teste seu código ───
if __name__ == "__main__":
    print("=== lru_cache ===")
    # Popula o cache
    for n in range(1, 11):
        fatorial(n)
    print(f"fatorial(10) = {fatorial(10)}")
    print(f"Cache info: {fatorial.cache_info()}")

    primos = [n for n in range(2, 30) if numero_primo(n)]
    print(f"Primos até 30: {primos}")
    print(f"Cache info: {numero_primo.cache_info()}")

    print("\n=== partial ===")
    print(f"quadrado(5)     = {quadrado(5)}")
    print(f"cubo(3)         = {cubo(3)}")
    print(f"raiz_quadrada(9) = {raiz_quadrada(9)}")
    print(f"em_reais(1500)  = {em_reais(1500)}")
    print(f"em_dolares(50)  = {em_dolares(50)}")
    print(f"em_euros(200)   = {em_euros(200)}")

    print("\n=== reduce ===")
    lista_aninhada = [[1, 2, 3], [4, 5], [6, 7, 8, 9]]
    print(f"flatten: {flatten(lista_aninhada)}")

    processar = composicao(str, lambda x: x * 2, int)
    print(f"composicao('5') = {processar('5')}")  # str(int("5") * 2) = "10"

    tamanhos = tamanho_produto_cartesiano([1,2,3], ['a','b'], [True, False])
    print(f"Produto cartesiano: {tamanhos} combinações")

    print("\n=== total_ordering ===")
    t1 = Temperatura(0)
    t2 = Temperatura(100)
    t3 = Temperatura(37)

    print(f"{t1} < {t2}:  {t1 < t2}")
    print(f"{t2} > {t3}:  {t2 > t3}")
    print(f"{t1} <= {t1}: {t1 <= t1}")
    print(f"{t3} >= {t2}: {t3 >= t2}")

    temps = [t2, t1, t3]
    print(f"Ordenadas: {sorted(temps)}")
