# ============================================================
# EXERCÍCIO 05 — collections: Análise de Texto e Dados
# Nível: Avançado
# Tema: Counter, defaultdict, namedtuple, deque, OrderedDict
# ============================================================
#
# Crie um analisador de texto e dados usando collections.
#
# REQUISITOS:
# 1. Usando Counter:
#    - top_palavras(texto, n) — as N palavras mais frequentes
#      (ignora stopwords e pontuação)
#    - comparar_textos(t1, t2) — retorna palavras em comum,
#      apenas em t1, apenas em t2 (como um diff)
#
# 2. Usando defaultdict:
#    - grafo_conexoes(pares) — dado [(A,B),(A,C),(B,C)],
#      retorna dict {A:[B,C], B:[A,C], C:[A,B]}
#    - indice_invertido(documentos) — dado dict {doc: texto},
#      retorna {palavra: [lista_de_docs_que_contêm]}
#
# 3. Usando namedtuple:
#    - Crie Ponto3D(x, y, z) com método distancia_ate(outro)
#    - Crie Carta(naipe, valor) com __str__ formatado
#
# 4. Usando deque:
#    - Implemente um HistoricoNavegacao com:
#      - visitar(url) — adiciona no histórico (máx 10)
#      - voltar() — retorna à URL anterior
#      - avancar() — avança se possível
#      - historico_completo() → lista de URLs visitadas
#
# RESULTADO ESPERADO:
# >>> top_palavras("o rato roeu a roupa do rei de roma", 3)
# [("o", 2), ("rato", 1), ("roeu", 1)]
# >>> grafo_conexoes([("A","B"),("A","C"),("B","C")])
# {"A": ["B","C"], "B": ["A","C"], "C": ["A","B"]}
#
# 💡 Dicas:
#   - from collections import Counter, defaultdict, namedtuple, deque
#   - Counter("texto".split()) conta palavras
#   - Counter subtração: c1 - c2 remove elementos comuns
#   - deque(maxlen=N) descarta automaticamente elementos velhos
#   - Para HistoricoNavegacao, use 2 deques: passado e futuro
# ============================================================

from collections import Counter, defaultdict, namedtuple, deque
from typing import List, Tuple, Dict
import math
import re


STOPWORDS = {"o", "a", "os", "as", "de", "do", "da", "dos", "das",
             "em", "no", "na", "nos", "nas", "e", "é", "um", "uma",
             "para", "por", "com", "que", "se", "ou", "não", "mas"}


def top_palavras(texto: str, n: int = 10) -> List[Tuple[str, int]]:
    # SEU CÓDIGO AQUI
    pass


def comparar_textos(t1: str, t2: str) -> dict:
    """Retorna {'comuns': set, 'apenas_t1': set, 'apenas_t2': set}"""
    # SEU CÓDIGO AQUI
    pass


def grafo_conexoes(pares: List[Tuple[str, str]]) -> Dict[str, List[str]]:
    # SEU CÓDIGO AQUI — use defaultdict(list)
    pass


def indice_invertido(documentos: Dict[str, str]) -> Dict[str, List[str]]:
    # SEU CÓDIGO AQUI — use defaultdict(list)
    pass


# ─── namedtuple ──────────────────────────────────────────────

_Ponto3D = namedtuple("Ponto3D", ["x", "y", "z"])

class Ponto3D(_Ponto3D):
    def distancia_ate(self, outro: "Ponto3D") -> float:
        # SEU CÓDIGO AQUI — use math.sqrt
        pass

    def __str__(self) -> str:
        return f"Ponto3D({self.x}, {self.y}, {self.z})"


_Carta = namedtuple("Carta", ["naipe", "valor"])

class Carta(_Carta):
    NAIPES = {"♠": "Espadas", "♥": "Copas", "♦": "Ouros", "♣": "Paus"}
    VALORES_ESPECIAIS = {1: "Ás", 11: "J", 12: "Q", 13: "K"}

    def __str__(self) -> str:
        # SEU CÓDIGO AQUI
        pass


# ─── HistoricoNavegacao ───────────────────────────────────────

class HistoricoNavegacao:
    def __init__(self, capacidade: int = 10):
        # SEU CÓDIGO AQUI — 2 deques: _passado e _futuro
        pass

    def visitar(self, url: str):
        # SEU CÓDIGO AQUI — adiciona e limpa o futuro
        pass

    def voltar(self) -> str | None:
        # SEU CÓDIGO AQUI
        pass

    def avancar(self) -> str | None:
        # SEU CÓDIGO AQUI
        pass

    @property
    def url_atual(self) -> str | None:
        # SEU CÓDIGO AQUI
        pass

    def historico_completo(self) -> List[str]:
        # SEU CÓDIGO AQUI — retorna lista de URLs do passado
        pass


# ─── Teste seu código ───
if __name__ == "__main__":
    texto = """
    Python é uma linguagem de programação incrível.
    Python foi criada em 1991 e é muito popular.
    A linguagem Python tem uma sintaxe simples e elegante.
    Muitas empresas usam Python para ciência de dados.
    Python tem uma comunidade enorme e é fácil de aprender.
    """

    print("=== Top Palavras ===")
    for palavra, freq in top_palavras(texto, 8):
        print(f"  {palavra:15} {freq}")

    print("\n=== Comparar Textos ===")
    t1 = "eu gosto de Python e JavaScript"
    t2 = "eu aprendo Python e não gosto de Java"
    resultado = comparar_textos(t1, t2)
    print(f"  Comuns:    {resultado['comuns']}")
    print(f"  Só em T1:  {resultado['apenas_t1']}")
    print(f"  Só em T2:  {resultado['apenas_t2']}")

    print("\n=== Grafo ===")
    pares = [("Alice","Bob"), ("Alice","Carlos"), ("Bob","Carlos"),
             ("Carlos","Diana")]
    grafo = grafo_conexoes(pares)
    for no, vizinhos in sorted(grafo.items()):
        print(f"  {no}: {vizinhos}")

    print("\n=== Índice Invertido ===")
    docs = {
        "doc1": "Python é ótimo para web e dados",
        "doc2": "dados e machine learning com Python",
        "doc3": "desenvolvimento web com JavaScript",
    }
    idx = indice_invertido(docs)
    for palavra in sorted(idx):
        if len(idx[palavra]) > 1:  # mostra só as que aparecem em múltiplos docs
            print(f"  '{palavra}': {idx[palavra]}")

    print("\n=== Ponto3D ===")
    p1 = Ponto3D(0, 0, 0)
    p2 = Ponto3D(1, 2, 2)
    print(f"  {p1}")
    print(f"  {p2}")
    print(f"  Distância: {p1.distancia_ate(p2):.4f}")  # 3.0

    print("\n=== Cartas ===")
    cartas = [Carta("♠", 1), Carta("♥", 13), Carta("♦", 7), Carta("♣", 11)]
    for carta in cartas:
        print(f"  {carta}")

    print("\n=== Histórico de Navegação ===")
    hist = HistoricoNavegacao(capacidade=5)
    for url in ["google.com", "github.com", "python.org", "docs.python.org"]:
        hist.visitar(url)

    print(f"  URL atual: {hist.url_atual}")
    print(f"  Voltar: {hist.voltar()}")
    print(f"  Voltar: {hist.voltar()}")
    print(f"  URL atual: {hist.url_atual}")
    print(f"  Avançar: {hist.avancar()}")
    hist.visitar("stackoverflow.com")  # deve limpar o futuro
    print(f"  Após nova visita: {hist.url_atual}")
    print(f"  Histórico: {hist.historico_completo()}")
