# ============================================================
# EXERCÍCIO 10 — *args e **kwargs
# Nível: Básico
# Tema: Funções variádicas, desempacotamento
# ============================================================
#
# Crie funções que usam *args e **kwargs para aceitar
# quantidade variável de argumentos.
#
# REQUISITOS:
# 1. calcular(*numeros, operacao="soma") → realiza a operação
#    em todos os números passados
#    - operacao pode ser: "soma", "media", "max", "min", "produto"
#
# 2. criar_relatorio(titulo, *itens, **config) → imprime um
#    relatório formatado onde:
#    - titulo: título do relatório
#    - *itens: linhas do relatório
#    - **config: opções como separador="=", largura=40, numerado=True
#
# 3. mesclar(**dicionarios) → recebe vários kwargs que são
#    dicionários e retorna um único dicionário mesclado
#    (valores mais recentes sobrescrevem os anteriores)
#
# RESULTADO ESPERADO:
# >>> calcular(1, 2, 3, 4, 5)
# 15
# >>> calcular(1, 2, 3, 4, 5, operacao="media")
# 3.0
# >>> calcular(10, 20, 5, operacao="max")
# 20
#
# >>> criar_relatorio("Vendas", "Produto A", "Produto B",
#                     separador="─", largura=30, numerado=True)
# ══════════════════════════════
#           Vendas
# ══════════════════════════════
# 1. Produto A
# 2. Produto B
# ══════════════════════════════
#
# 💡 Dicas:
#   - *args vira uma tupla dentro da função
#   - **kwargs vira um dicionário dentro da função
#   - Use kwargs.get("chave", valor_padrao) para valores opcionais
#   - Para produto: use from functools import reduce
# ============================================================

from functools import reduce


def calcular(*numeros: float, operacao: str = "soma") -> float:
    # SEU CÓDIGO AQUI
    pass


def criar_relatorio(titulo: str, *itens: str, **config):
    # SEU CÓDIGO AQUI
    # config padrões: separador="=", largura=40, numerado=False
    pass


def mesclar(**dicionarios) -> dict:
    # SEU CÓDIGO AQUI
    pass


# ─── Teste seu código ───
if __name__ == "__main__":
    print("=== Testando calcular() ===")
    print(calcular(1, 2, 3, 4, 5))                      # 15
    print(calcular(1, 2, 3, 4, 5, operacao="media"))     # 3.0
    print(calcular(10, 20, 5, operacao="max"))           # 20
    print(calcular(10, 20, 5, operacao="min"))           # 5
    print(calcular(2, 3, 4, operacao="produto"))         # 24

    print("\n=== Testando criar_relatorio() ===")
    criar_relatorio(
        "Relatório de Vendas",
        "Produto A — R$ 1500",
        "Produto B — R$ 2300",
        "Produto C — R$ 800",
        separador="═",
        largura=40,
        numerado=True,
    )

    print("\n=== Testando mesclar() ===")
    padrao = {"tema": "claro", "idioma": "pt-BR", "debug": False}
    usuario = {"tema": "escuro", "notificacoes": True}
    resultado = mesclar(padrao=padrao, usuario=usuario)
    print(resultado)
