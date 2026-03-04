# ============================================================
# DESAFIO — Sistema de Biblioteca
# Nível: Básico
# Tema: Classes + JSON + try/except + datetime
# ============================================================
#
# Crie um sistema completo de gerenciamento de biblioteca
# que usa tudo que você aprendeu no nível básico.
#
# REQUISITOS:
#
# ── Classe Livro ──────────────────────────────────────────
# Atributos: titulo, autor, ano, isbn, disponivel (default True)
# Métodos:
#   - to_dict() → converte para dicionário (para salvar em JSON)
#   - from_dict(d) → método de classe que cria um Livro a partir de dict
#
# ── Classe Biblioteca ─────────────────────────────────────
# Atributos: nome, _livros (list), ARQUIVO = "biblioteca.json"
# Métodos:
#   - adicionar_livro(livro) → adiciona e salva
#   - buscar_por_titulo(titulo) → busca parcial (case-insensitive)
#   - buscar_por_autor(autor) → retorna lista de livros do autor
#   - emprestar(isbn) → marca como disponivel=False
#     lança ValueError se não disponível
#   - devolver(isbn) → marca como disponivel=True
#   - listar_disponiveis() → lista só os disponíveis
#   - relatorio() → imprime estatísticas da biblioteca
#   - _salvar() → salva _livros em JSON
#   - _carregar() → carrega JSON no início
#
# RESULTADO ESPERADO:
# >>> bib = Biblioteca("Minha Biblioteca")
# >>> bib.adicionar_livro(Livro("Python Crash Course", "Eric Matthes", 2019, "978-1"))
# >>> bib.emprestar("978-1")
# >>> bib.listar_disponiveis()
# (lista sem o livro emprestado)
#
# 💡 Dicas:
#   - O __init__ da Biblioteca deve chamar self._carregar()
#   - Use [livro.to_dict() for livro in self._livros] para salvar
#   - Use [Livro.from_dict(d) for d in dados] para carregar
#   - Trate FileNotFoundError e json.JSONDecodeError no _carregar()
# ============================================================

import json
from datetime import datetime
from typing import List, Optional


class Livro:
    def __init__(self, titulo: str, autor: str, ano: int,
                 isbn: str, disponivel: bool = True):
        self.titulo = titulo
        self.autor = autor
        self.ano = ano
        self.isbn = isbn
        self.disponivel = disponivel

    def to_dict(self) -> dict:
        # SEU CÓDIGO AQUI
        pass

    @classmethod
    def from_dict(cls, dados: dict) -> "Livro":
        # SEU CÓDIGO AQUI
        pass

    def __str__(self) -> str:
        status = "✅ Disponível" if self.disponivel else "❌ Emprestado"
        return f'"{self.titulo}" — {self.autor} ({self.ano}) [{status}]'


class Biblioteca:
    ARQUIVO = "biblioteca.json"

    def __init__(self, nome: str):
        self.nome = nome
        self._livros: List[Livro] = []
        self._carregar()

    def adicionar_livro(self, livro: Livro):
        # SEU CÓDIGO AQUI
        pass

    def buscar_por_titulo(self, titulo: str) -> List[Livro]:
        # SEU CÓDIGO AQUI
        pass

    def buscar_por_autor(self, autor: str) -> List[Livro]:
        # SEU CÓDIGO AQUI
        pass

    def emprestar(self, isbn: str):
        # SEU CÓDIGO AQUI
        pass

    def devolver(self, isbn: str):
        # SEU CÓDIGO AQUI
        pass

    def listar_disponiveis(self) -> List[Livro]:
        # SEU CÓDIGO AQUI
        pass

    def relatorio(self):
        # SEU CÓDIGO AQUI
        # Mostre: nome, total, disponíveis, emprestados, autores únicos
        pass

    def _salvar(self):
        # SEU CÓDIGO AQUI
        pass

    def _carregar(self):
        # SEU CÓDIGO AQUI
        pass


# ─── Teste seu código ───
if __name__ == "__main__":
    bib = Biblioteca("Minha Biblioteca Python")

    # Adicionando livros
    livros = [
        Livro("Python Crash Course", "Eric Matthes", 2019, "978-1593279288"),
        Livro("Fluent Python", "Luciano Ramalho", 2022, "978-1492056355"),
        Livro("Clean Code", "Robert C. Martin", 2008, "978-0132350884"),
        Livro("The Pragmatic Programmer", "Andy Hunt", 2019, "978-0135957059"),
        Livro("Automate the Boring Stuff", "Al Sweigart", 2020, "978-1593279929"),
    ]
    for livro in livros:
        bib.adicionar_livro(livro)

    print("=== BIBLIOTECA ===\n")
    bib.relatorio()

    print("\n=== EMPRÉSTIMOS ===")
    bib.emprestar("978-1593279288")
    bib.emprestar("978-0132350884")

    print("\nLivros disponíveis:")
    for livro in bib.listar_disponiveis():
        print(f"  {livro}")

    print("\n=== BUSCA ===")
    resultados = bib.buscar_por_titulo("python")
    for r in resultados:
        print(f"  {r}")

    print("\n=== DEVOLUÇÃO ===")
    bib.devolver("978-1593279288")
    print("Após devolver Python Crash Course:")
    print(f"  Disponíveis: {len(bib.listar_disponiveis())}")

    print("\n=== ERRO ESPERADO ===")
    try:
        bib.emprestar("978-0132350884")  # já emprestado
    except ValueError as e:
        print(f"  {e}")
