# ============================================================
# EXERCÍCIO 07 — Context Managers Customizados
# Nível: Intermediário
# Tema: __enter__/__exit__, @contextmanager, with
# ============================================================
#
# Crie context managers para situações comuns de programação.
#
# REQUISITOS:
# 1. Classe ConexaoSimulada — simula conexão a banco de dados
#    - __enter__: "abre" conexão, imprime mensagem, retorna self
#    - __exit__: "fecha" conexão, imprime mensagem
#    - Se ocorrer exceção, imprime "Rollback!" e retorna False
#    - Métodos: executar(sql), commit()
#
# 2. @contextmanager timer(descricao) — mede o tempo de um bloco
#    e imprime "descricao: X.XXXs" ao sair
#
# 3. @contextmanager diretorio_temp() — cria uma pasta temporária,
#    cede para o bloco with, e deleta a pasta ao sair
#    (mesmo que ocorra exceção!)
#
# 4. Classe Suprimir(*excecoes) — suprime as exceções listadas
#    (similar ao contextlib.suppress)
#
# RESULTADO ESPERADO:
# with ConexaoSimulada("localhost") as conn:
#     conn.executar("SELECT * FROM users")
#     conn.commit()
# → Conectado a localhost
# → Executando: SELECT * FROM users
# → Commit realizado.
# → Desconectado de localhost
#
# 💡 Dicas:
#   - from contextlib import contextmanager
#   - import tempfile, shutil, os, time
#   - Em @contextmanager, use try/finally para garantir limpeza
#   - No __exit__, tipo_exc é None se não houve exceção
#   - Retornar True em __exit__ suprime a exceção
# ============================================================

import time
import shutil
import tempfile
from pathlib import Path
from contextlib import contextmanager


class ConexaoSimulada:
    def __init__(self, host: str):
        # SEU CÓDIGO AQUI
        pass

    def __enter__(self):
        # SEU CÓDIGO AQUI
        pass

    def __exit__(self, tipo_exc, valor_exc, traceback):
        # SEU CÓDIGO AQUI
        pass

    def executar(self, sql: str):
        # SEU CÓDIGO AQUI
        pass

    def commit(self):
        # SEU CÓDIGO AQUI
        pass


@contextmanager
def timer(descricao: str):
    # SEU CÓDIGO AQUI
    pass


@contextmanager
def diretorio_temp():
    # SEU CÓDIGO AQUI
    # Crie o diretório, yield o Path para ele, depois delete
    pass


class Suprimir:
    def __init__(self, *excecoes):
        # SEU CÓDIGO AQUI
        pass

    def __enter__(self):
        # SEU CÓDIGO AQUI
        pass

    def __exit__(self, tipo_exc, valor_exc, traceback):
        # SEU CÓDIGO AQUI — retorne True para suprimir a exceção
        pass


# ─── Teste seu código ───
if __name__ == "__main__":
    print("=== ConexaoSimulada (sucesso) ===")
    with ConexaoSimulada("localhost:5432") as conn:
        conn.executar("SELECT * FROM usuarios")
        conn.executar("INSERT INTO logs VALUES ('teste')")
        conn.commit()

    print("\n=== ConexaoSimulada (com erro) ===")
    try:
        with ConexaoSimulada("localhost:5432") as conn:
            conn.executar("DELETE FROM usuarios")
            raise RuntimeError("Erro inesperado na operação!")
    except RuntimeError as e:
        print(f"Exceção propagada: {e}")

    print("\n=== @timer ===")
    with timer("Cálculo intensivo"):
        total = sum(x**2 for x in range(1_000_000))
    print(f"Resultado: {total}")

    print("\n=== @diretorio_temp ===")
    with diretorio_temp() as pasta:
        print(f"Pasta criada: {pasta}")
        (pasta / "arquivo.txt").write_text("teste")
        print(f"Arquivos: {list(pasta.iterdir())}")
        print(f"Pasta existe: {pasta.exists()}")
    print(f"Pasta após 'with': {pasta.exists()}")  # deve ser False

    print("\n=== Suprimir ===")
    with Suprimir(ZeroDivisionError, ValueError):
        resultado = 10 / 0  # não vai estourar!
    print("Exceção suprimida com sucesso!")

    with Suprimir(ValueError):
        int("não é número")  # suprimido
    print("ValueError suprimido!")

    # TypeError NÃO está na lista — deve propagar
    try:
        with Suprimir(ValueError):
            None + 1
    except TypeError:
        print("TypeError propagado corretamente!")
