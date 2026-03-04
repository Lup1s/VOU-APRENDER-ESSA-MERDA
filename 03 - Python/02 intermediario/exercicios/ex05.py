# ============================================================
# EXERCÍCIO 05 — Decoradores: log, timer, retry, cache
# Nível: Intermediário
# Tema: Decoradores com functools.wraps
# ============================================================
#
# Crie 4 decoradores úteis para uso geral.
#
# REQUISITOS:
# 1. @log_chamada — imprime o nome da função, os argumentos
#    e o valor retornado a cada chamada
#
# 2. @medir_tempo — imprime o tempo de execução em segundos
#
# 3. @retry(max_tentativas, espera) — se a função lançar
#    uma exceção, tenta novamente até max_tentativas vezes
#    com espera segundos entre tentativas
#
# 4. @cache_simples — memoriza resultados para os mesmos
#    argumentos (implementar sem lru_cache)
#
# RESULTADO ESPERADO:
# @log_chamada
# def somar(a, b): return a + b
# >>> somar(3, 4)
# [LOG] somar chamada com args=(3, 4), kwargs={}
# [LOG] somar retornou 7
# 7
#
# @retry(max_tentativas=3, espera=0)
# def funcao_instavel(): ...
# (tenta até 3 vezes antes de lançar a exceção)
#
# 💡 Dicas:
#   - from functools import wraps — SEMPRE use em decoradores!
#   - import time — time.time() para medir, time.sleep() para espera
#   - Para cache_simples, use um dict dentro do wrapper
#   - Para retry, use um loop for com try/except dentro
# ============================================================

import time
from functools import wraps


def log_chamada(func):
    # SEU CÓDIGO AQUI
    pass


def medir_tempo(func):
    # SEU CÓDIGO AQUI
    pass


def retry(max_tentativas: int = 3, espera: float = 1.0):
    """Decorador com argumentos — retorna o decorador real."""
    def decorador(func):
        # SEU CÓDIGO AQUI
        pass
    return decorador


def cache_simples(func):
    # SEU CÓDIGO AQUI
    # Dica: crie um dicionário _cache = {} dentro da função wrapper
    pass


# ─── Teste seu código ───
if __name__ == "__main__":
    print("=== @log_chamada ===")
    @log_chamada
    def somar(a: int, b: int) -> int:
        return a + b

    somar(3, 4)
    somar(10, 20)

    print("\n=== @medir_tempo ===")
    @medir_tempo
    def trabalho_pesado(n: int) -> int:
        return sum(range(n))

    resultado = trabalho_pesado(5_000_000)
    print(f"Resultado: {resultado}")

    print("\n=== @retry ===")
    tentativas = [0]

    @retry(max_tentativas=3, espera=0)
    def funcao_instavel():
        tentativas[0] += 1
        if tentativas[0] < 3:
            raise ConnectionError(f"Falha na tentativa {tentativas[0]}")
        return f"Sucesso na tentativa {tentativas[0]}!"

    print(funcao_instavel())

    print("\n=== @cache_simples ===")
    chamadas = [0]

    @cache_simples
    def fibonacci(n: int) -> int:
        chamadas[0] += 1
        if n <= 1:
            return n
        return fibonacci(n - 1) + fibonacci(n - 2)

    print(fibonacci(10))
    print(fibonacci(10))  # deve usar cache, não chamar de novo
    print(f"Chamadas reais à função: {chamadas[0]}")

    print("\n=== Combinando decoradores ===")
    @log_chamada
    @medir_tempo
    def calcular_primo(n: int) -> bool:
        if n < 2:
            return False
        return all(n % i != 0 for i in range(2, int(n**0.5) + 1))

    calcular_primo(999983)
