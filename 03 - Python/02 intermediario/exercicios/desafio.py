# ============================================================
# DESAFIO — Sistema de Estoque com CSV
# Nível: Intermediário
# Tema: dataclass + CSV + exceções customizadas + decoradores
# ============================================================
#
# Crie um sistema completo de controle de estoque que usa
# todos os conceitos do nível intermediário.
#
# REQUISITOS:
#
# ── Exceções Customizadas ─────────────────────────────────
# EstoqueError (base)
#   ├── ProdutoNaoEncontrado(codigo)
#   ├── EstoqueInsuficiente(codigo, disponiveis, solicitados)
#   └── ProdutoDuplicado(codigo)
#
# ── @dataclass Produto ────────────────────────────────────
# codigo: str, nome: str, preco: float, estoque: int, categoria: str
# __post_init__: valida preco >= 0 e estoque >= 0
# to_row() → lista para CSV
# from_row(row) → @classmethod, cria a partir de lista de strings
#
# ── Decorador @log_operacao ───────────────────────────────
# Imprime "[ESTOQUE] operacao — resultado" para cada método chamado
#
# ── Classe GerenciadorEstoque ─────────────────────────────
# Métodos:
#   - adicionar(produto) — adiciona ao estoque, lança ProdutoDuplicado
#   - buscar(codigo) — retorna Produto, lança ProdutoNaoEncontrado
#   - vender(codigo, quantidade) — atualiza estoque, lança EstoqueInsuficiente
#   - repor(codigo, quantidade) — aumenta estoque
#   - listar(categoria=None) — lista todos ou filtra por categoria
#   - relatorio() — estatísticas completas
#   - _salvar() / _carregar() — persistência CSV com DictWriter/DictReader
#
# RESULTADO ESPERADO:
# Ao executar o arquivo, demonstrar todas as operações
# com mensagens claras de sucesso e erro.
#
# 💡 Dicas:
#   - Use @dataclass com from_row como @classmethod
#   - O @log_operacao deve usar functools.wraps
#   - Salve no CSV as colunas: codigo, nome, preco, estoque, categoria
# ============================================================

import csv
from dataclasses import dataclass
from functools import wraps
from typing import List, Optional
from pathlib import Path


# ─── Exceções ────────────────────────────────────────────────

class EstoqueError(Exception):
    pass

class ProdutoNaoEncontrado(EstoqueError):
    def __init__(self, codigo: str):
        # SEU CÓDIGO AQUI
        pass

class EstoqueInsuficiente(EstoqueError):
    def __init__(self, codigo: str, disponiveis: int, solicitados: int):
        # SEU CÓDIGO AQUI
        pass

class ProdutoDuplicado(EstoqueError):
    def __init__(self, codigo: str):
        # SEU CÓDIGO AQUI
        pass


# ─── Decorador ───────────────────────────────────────────────

def log_operacao(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        # SEU CÓDIGO AQUI
        pass
    return wrapper


# ─── dataclass Produto ───────────────────────────────────────

@dataclass
class Produto:
    codigo: str
    nome: str
    preco: float
    estoque: int
    categoria: str

    def __post_init__(self):
        # SEU CÓDIGO AQUI
        pass

    def to_row(self) -> list:
        # SEU CÓDIGO AQUI
        pass

    @classmethod
    def from_row(cls, row: list) -> "Produto":
        # SEU CÓDIGO AQUI — row = [codigo, nome, preco, estoque, categoria]
        pass


# ─── Gerenciador ─────────────────────────────────────────────

class GerenciadorEstoque:
    ARQUIVO = "estoque.csv"
    CABECALHO = ["codigo", "nome", "preco", "estoque", "categoria"]

    def __init__(self):
        self._produtos: dict[str, Produto] = {}
        self._carregar()

    @log_operacao
    def adicionar(self, produto: Produto) -> str:
        # SEU CÓDIGO AQUI
        pass

    @log_operacao
    def buscar(self, codigo: str) -> Produto:
        # SEU CÓDIGO AQUI
        pass

    @log_operacao
    def vender(self, codigo: str, quantidade: int) -> float:
        # SEU CÓDIGO AQUI — retorna o valor total da venda
        pass

    @log_operacao
    def repor(self, codigo: str, quantidade: int) -> str:
        # SEU CÓDIGO AQUI
        pass

    def listar(self, categoria: Optional[str] = None) -> List[Produto]:
        # SEU CÓDIGO AQUI
        pass

    def relatorio(self):
        # SEU CÓDIGO AQUI — imprime estatísticas completas
        pass

    def _salvar(self):
        # SEU CÓDIGO AQUI — salva todos em CSV
        pass

    def _carregar(self):
        # SEU CÓDIGO AQUI — carrega CSV
        pass


# ─── Teste seu código ───
if __name__ == "__main__":
    estoque = GerenciadorEstoque()

    print("=== Adicionando Produtos ===")
    produtos = [
        Produto("P001", "Notebook Dell", 4500.00, 15, "Eletrônicos"),
        Produto("P002", "Mouse Logitech", 120.00, 50, "Eletrônicos"),
        Produto("P003", "Cadeira Gamer", 1200.00, 8, "Móveis"),
        Produto("P004", "Mesa de Escritório", 850.00, 5, "Móveis"),
        Produto("P005", "Teclado Mecânico", 350.00, 25, "Eletrônicos"),
    ]
    for p in produtos:
        print(estoque.adicionar(p))

    print("\n=== Vendas ===")
    print(f"Venda P001 x3: R$ {estoque.vender('P001', 3):.2f}")
    print(f"Venda P002 x10: R$ {estoque.vender('P002', 10):.2f}")

    print("\n=== Reposição ===")
    print(estoque.repor("P003", 5))

    print("\n=== Busca ===")
    p = estoque.buscar("P001")
    print(f"Encontrado: {p.nome} — {p.estoque} em estoque")

    print("\n=== Listagem por categoria ===")
    print("Eletrônicos:")
    for p in estoque.listar("Eletrônicos"):
        print(f"  [{p.codigo}] {p.nome} — {p.estoque} unid.")

    print("\n=== Relatório ===")
    estoque.relatorio()

    print("\n=== Erros Esperados ===")
    try:
        estoque.adicionar(Produto("P001", "Duplicado", 0, 0, "X"))
    except ProdutoDuplicado as e:
        print(f"ProdutoDuplicado: {e}")

    try:
        estoque.vender("P001", 1000)
    except EstoqueInsuficiente as e:
        print(f"EstoqueInsuficiente: {e}")

    try:
        estoque.buscar("INEXISTENTE")
    except ProdutoNaoEncontrado as e:
        print(f"ProdutoNaoEncontrado: {e}")
