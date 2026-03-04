# ============================================================
# EXERCÍCIO 08 — Type Hints Completos
# Nível: Intermediário
# Tema: Tipagem estática com typing — Optional, Union, List, Dict
# ============================================================
#
# Adicione type hints completos a todas as funções e crie
# funções que usem os tipos avançados do módulo typing.
#
# REQUISITOS:
# 1. Reescreva as funções abaixo adicionando type hints corretos
#    em todos os parâmetros e retornos
#
# 2. Crie a função encontrar_duplicatas que retorna os elementos
#    que aparecem mais de uma vez em uma lista
#
# 3. Crie a função agrupar_por que agrupa uma lista de dicionários
#    por uma chave específica
#
# 4. Crie a função pipeline que aplica uma lista de funções
#    em sequência a um valor inicial
#
# 5. Crie uma TypedDict para representar dados de usuário
#
# RESULTADO ESPERADO:
# >>> encontrar_duplicatas([1, 2, 2, 3, 4, 4, 4])
# {2, 4}
# >>> agrupar_por([{"dept":"TI","nome":"Ana"},{"dept":"RH","nome":"Bob"},
#                  {"dept":"TI","nome":"Carlos"}], "dept")
# {"TI": [...], "RH": [...]}
# >>> pipeline(5, [lambda x: x*2, lambda x: x+1, str])
# "11"
#
# 💡 Dicas:
#   - from typing import Optional, Union, List, Dict, Set, Tuple, Callable
#   - from typing import TypedDict — para criar tipos de dicionários
#   - Callable[[int], str] = função que recebe int e retorna str
#   - Para Python 3.10+: int | str ao invés de Union[int, str]
# ============================================================

from typing import (
    Optional, Union, List, Dict, Set, Tuple,
    Callable, Any, TypeVar, Sequence
)

try:
    from typing import TypedDict
except ImportError:
    from typing_extensions import TypedDict

T = TypeVar("T")


# ── TypedDict para Usuário ──────────────────────────────────
class DadosUsuario(TypedDict):
    # SEU CÓDIGO AQUI — defina os campos: id, nome, email, idade
    pass


# ── Funções com type hints ──────────────────────────────────
def saudacao(nome: str, formal: bool = False) -> str:
    if formal:
        return f"Prezado(a) {nome},"
    return f"Oi, {nome}!"


# Adicione type hints à função abaixo:
def buscar_usuario(usuarios, user_id):
    """Retorna o usuário com o id dado, ou None se não encontrado."""
    for u in usuarios:
        if u["id"] == user_id:
            return u
    return None


# Adicione type hints à função abaixo:
def filtrar_maiores(numeros, minimo):
    """Retorna uma nova lista com os números >= minimo."""
    return [n for n in numeros if n >= minimo]


def encontrar_duplicatas(lista: List[T]) -> Set[T]:
    # SEU CÓDIGO AQUI
    pass


def agrupar_por(itens: List[Dict[str, Any]], chave: str) -> Dict[str, List[Dict]]:
    # SEU CÓDIGO AQUI
    pass


def pipeline(valor: Any, funcoes: List[Callable]) -> Any:
    # SEU CÓDIGO AQUI
    pass


def criar_usuario(id: int, nome: str, email: str,
                  idade: Optional[int] = None) -> DadosUsuario:
    # SEU CÓDIGO AQUI
    pass


# ─── Teste seu código ───
if __name__ == "__main__":
    print("=== Saudações ===")
    print(saudacao("Ana"))
    print(saudacao("Ana", formal=True))

    print("\n=== Buscar usuário ===")
    usuarios = [
        {"id": 1, "nome": "Ana"},
        {"id": 2, "nome": "Bob"},
    ]
    print(buscar_usuario(usuarios, 1))
    print(buscar_usuario(usuarios, 99))  # None

    print("\n=== Filtrar maiores ===")
    print(filtrar_maiores([3, 7, 1, 9, 4, 6], 5))

    print("\n=== Duplicatas ===")
    print(encontrar_duplicatas([1, 2, 2, 3, 4, 4, 4, 5]))
    print(encontrar_duplicatas(["a", "b", "a", "c", "b"]))

    print("\n=== Agrupar por ===")
    funcionarios = [
        {"nome": "Ana",    "dept": "TI"},
        {"nome": "Bob",    "dept": "RH"},
        {"nome": "Carlos", "dept": "TI"},
        {"nome": "Diana",  "dept": "RH"},
        {"nome": "Eduardo","dept": "TI"},
    ]
    grupos = agrupar_por(funcionarios, "dept")
    for dept, membros in grupos.items():
        nomes = [m["nome"] for m in membros]
        print(f"  {dept}: {nomes}")

    print("\n=== Pipeline ===")
    resultado = pipeline(
        "  hello world  ",
        [str.strip, str.title, lambda s: s + "!"]
    )
    print(resultado)   # "Hello World!"

    num_result = pipeline(5, [lambda x: x * 2, lambda x: x + 1, str])
    print(num_result)  # "11"

    print("\n=== TypedDict ===")
    usuario = criar_usuario(1, "Ana Silva", "ana@email.com", 25)
    print(usuario)
