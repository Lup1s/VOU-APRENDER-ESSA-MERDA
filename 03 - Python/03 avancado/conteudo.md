# 🐍 Python Avançado — Conteúdo

> **Pré-requisito:** Python Intermediário (encapsulamento, decoradores,
> generators, context managers, type hints, dataclasses, ABCs).

---

## 1. 🔗 Herança Múltipla e MRO

Python suporta herança de múltiplas classes. O **MRO** (Method Resolution
Order) define a ordem em que Python busca métodos nas superclasses.

```
        Veiculo
       /       \
  Terrestre   Aquatico
       \       /
       Anfibio          ← Diamond Problem
```

```python
class Veiculo:
    def __init__(self, nome: str):
        self.nome = nome

    def mover(self) -> str:
        return f"{self.nome} está se movendo."


class Terrestre(Veiculo):
    def mover(self) -> str:
        return f"{self.nome} rodando na terra."


class Aquatico(Veiculo):
    def mover(self) -> str:
        return f"{self.nome} navegando na água."


class Anfibio(Terrestre, Aquatico):
    """Herda de ambos — MRO determina qual 'mover' usar."""
    pass


a = Anfibio("Veículo Anfíbio")
print(a.mover())  # "... rodando na terra." ← Terrestre vem primeiro no MRO

# Verificando o MRO
print(Anfibio.__mro__)
# (<class 'Anfibio'>, <class 'Terrestre'>, <class 'Aquatico'>,
#  <class 'Veiculo'>, <class 'object'>)

# super() em herança múltipla — passa pela cadeia MRO
class A:
    def metodo(self):
        print("A")
        super().metodo()  # chama o próximo no MRO!

class B(A):
    def metodo(self):
        print("B")
        super().metodo()

class C(A):
    def metodo(self):
        print("C")
        super().metodo()

class D(B, C):
    def metodo(self):
        print("D")
        super().metodo()

# D().metodo()  → D → B → C → A (segue o MRO exato)
```

---

## 2. ⚡ functools — Ferramentas para Funções

`functools` oferece utilitários de ordem superior para funções.

```python
from functools import partial, reduce, lru_cache

# ─── lru_cache — Memorização (cache automático) ───
@lru_cache(maxsize=128)
def fibonacci(n: int) -> int:
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

print(fibonacci(50))    # rápido! resultado cacheado para chamadas futuras

# ─── partial — "Congelar" argumentos de uma função ───
def potencia(base: float, expoente: float) -> float:
    return base ** expoente

quadrado = partial(potencia, expoente=2)
cubo     = partial(potencia, expoente=3)

print(quadrado(5))   # 25.0
print(cubo(3))       # 27.0

# ─── reduce — Acumular uma sequência em um único valor ───
from functools import reduce

numeros = [1, 2, 3, 4, 5]
produto = reduce(lambda acc, x: acc * x, numeros)
print(produto)  # 120  (1*2*3*4*5)

maximo = reduce(lambda a, b: a if a > b else b, numeros)
print(maximo)   # 5
```

---

## 3. 🔄 itertools — Combinações e Iterações Avançadas

`itertools` fornece iteradores de alta performance para laços complexos.

```python
import itertools

# ─── count, cycle, repeat ───
counter = itertools.count(start=10, step=2)
print([next(counter) for _ in range(5)])   # [10, 12, 14, 16, 18]

ciclico = itertools.cycle(["A", "B", "C"])
print([next(ciclico) for _ in range(7)])   # ['A','B','C','A','B','C','A']

# ─── chain — Concatenar iteráveis ───
combined = itertools.chain([1, 2], [3, 4], [5, 6])
print(list(combined))   # [1, 2, 3, 4, 5, 6]

# ─── combinations e permutations ───
letras = ["A", "B", "C"]
print(list(itertools.combinations(letras, 2)))
# [('A','B'), ('A','C'), ('B','C')]

print(list(itertools.permutations(letras, 2)))
# [('A','B'), ('A','C'), ('B','A'), ('B','C'), ('C','A'), ('C','B')]

# ─── product — Produto cartesiano ───
print(list(itertools.product([0, 1], repeat=3)))
# [(0,0,0), (0,0,1), (0,1,0), (0,1,1), (1,0,0), ...]

# ─── groupby — Agrupar por chave ───
dados = [
    {"nome": "Ana", "dept": "TI"},
    {"nome": "Bob", "dept": "TI"},
    {"nome": "Carlos", "dept": "RH"},
]
dados_ord = sorted(dados, key=lambda x: x["dept"])
for dept, grupo in itertools.groupby(dados_ord, key=lambda x: x["dept"]):
    nomes = [p["nome"] for p in grupo]
    print(f"{dept}: {nomes}")
```

---

## 4. 🔍 Expressões Regulares — re

O módulo `re` permite buscar, validar e transformar texto com padrões.

```
PADRÃO     SIGNIFICADO              EXEMPLO
─────────────────────────────────────────────────────────────
.          Qualquer caractere       "a.c" → "abc", "axc"
\d         Dígito (0-9)             "\d+" → "123"
\w         Palavra (a-z, 0-9, _)   "\w+" → "hello_42"
\s         Espaço/tab/newline       "\s+" → "   "
^          Início da string         "^Olá" → começa com "Olá"
$          Fim da string            "fim$" → termina com "fim"
+          1 ou mais                "\d+" → um ou mais dígitos
*          0 ou mais                "\d*" → zero ou mais dígitos
?          0 ou 1 (opcional)        "colou?r" → "color" ou "colour"
{n,m}      Entre n e m vezes        "\d{2,4}" → 2 a 4 dígitos
[abc]      Um desses chars          "[aeiou]" → vogais
(grupo)    Captura um grupo         "(\d+)-(\w+)"
```

```python
import re

texto = "Contato: joao@email.com ou +55 (11) 98765-4321"

# re.search — encontra a PRIMEIRA ocorrência
email_match = re.search(r"[\w.]+@[\w.]+\.\w{2,}", texto)
if email_match:
    print("Email:", email_match.group())   # joao@email.com

# re.findall — encontra TODAS as ocorrências
numeros = re.findall(r"\d+", texto)
print("Números:", numeros)   # ['55', '11', '98765', '4321']

# re.sub — substituir padrão
texto_limpo = re.sub(r"\s+", " ", "muito    espaço    aqui")
print(texto_limpo)   # "muito espaço aqui"

# re.compile — compilar padrão para reutilizar (mais eficiente)
padrao_cpf = re.compile(r"\d{3}\.\d{3}\.\d{3}-\d{2}")
cpfs_validos = ["123.456.789-09", "999.888.777-66", "invalido123"]
for cpf in cpfs_validos:
    if padrao_cpf.fullmatch(cpf):
        print(f"CPF válido: {cpf}")

# Grupos de captura
data_pattern = re.compile(r"(\d{2})/(\d{2})/(\d{4})")
match = data_pattern.search("Nascimento: 15/06/1995")
if match:
    dia, mes, ano = match.groups()
    print(f"Ano: {ano}, Mês: {mes}, Dia: {dia}")
```

---

## 5. 📚 collections — Estruturas de Dados Avançadas

O módulo `collections` oferece contêineres especializados.

```python
from collections import Counter, defaultdict, namedtuple, deque, OrderedDict

# ─── Counter — contar ocorrências ───
votos = ["Ana", "Bob", "Ana", "Carlos", "Bob", "Ana"]
contagem = Counter(votos)
print(contagem)                    # Counter({'Ana': 3, 'Bob': 2, 'Carlos': 1})
print(contagem.most_common(2))     # [('Ana', 3), ('Bob', 2)]

palavras = "the quick brown fox jumps over the lazy dog".split()
freq = Counter(palavras)
print(freq["the"])   # 2

# ─── defaultdict — dicionário com valor padrão ───
grupos = defaultdict(list)
alunos = [("TI", "Ana"), ("RH", "Bob"), ("TI", "Carlos")]
for dept, nome in alunos:
    grupos[dept].append(nome)
print(dict(grupos))   # {'TI': ['Ana', 'Carlos'], 'RH': ['Bob']}

# ─── namedtuple — tupla com nomes de campo ───
Ponto = namedtuple("Ponto", ["x", "y"])
p = Ponto(3.0, 4.0)
print(p.x, p.y)     # 3.0 4.0
print(p[0], p[1])   # 3.0 4.0 ← também funciona como tupla!
print(p._asdict())  # {'x': 3.0, 'y': 4.0}

# ─── deque — fila de duas pontas eficiente ───
fila = deque([1, 2, 3], maxlen=5)
fila.appendleft(0)    # adiciona no início: deque([0, 1, 2, 3])
fila.append(4)        # adiciona no fim:    deque([0, 1, 2, 3, 4])
fila.append(5)        # excede maxlen → remove o mais antigo
print(fila)           # deque([1, 2, 3, 4, 5], maxlen=5)
```

---

## 6. 🧪 Testes Unitários — unittest

Testes automatizados garantem que seu código funciona corretamente
e continua funcionando após mudanças futuras.

```python
import unittest

# ─── Código a ser testado ───
def dividir(a: float, b: float) -> float:
    if b == 0:
        raise ZeroDivisionError("Divisão por zero não permitida.")
    return a / b

class Pilha:
    def __init__(self):
        self._itens = []

    def push(self, item):
        self._itens.append(item)

    def pop(self):
        if not self._itens:
            raise IndexError("Pilha vazia.")
        return self._itens.pop()

    @property
    def topo(self):
        return self._itens[-1] if self._itens else None


# ─── Arquivo de testes ───
class TestDividir(unittest.TestCase):

    def test_divisao_normal(self):
        self.assertEqual(dividir(10, 2), 5.0)

    def test_divisao_float(self):
        self.assertAlmostEqual(dividir(1, 3), 0.333, places=3)

    def test_divisao_por_zero(self):
        with self.assertRaises(ZeroDivisionError):
            dividir(5, 0)


class TestPilha(unittest.TestCase):

    def setUp(self):
        """Executado ANTES de cada teste."""
        self.pilha = Pilha()

    def test_push_pop(self):
        self.pilha.push(1)
        self.pilha.push(2)
        self.assertEqual(self.pilha.pop(), 2)

    def test_topo(self):
        self.assertIsNone(self.pilha.topo)
        self.pilha.push("X")
        self.assertEqual(self.pilha.topo, "X")

    def test_pop_vazia(self):
        with self.assertRaises(IndexError):
            self.pilha.pop()


if __name__ == "__main__":
    unittest.main()
```

---

## 7. 🏗️ Padrões de Projeto — Design Patterns

Padrões de projeto são soluções reutilizáveis para problemas comuns de design.

```python
# ─── SINGLETON — garantir que existe apenas UMA instância ───
class Configuracao:
    _instancia = None

    def __new__(cls):
        if cls._instancia is None:
            cls._instancia = super().__new__(cls)
            cls._instancia.debug = False
            cls._instancia.versao = "1.0.0"
        return cls._instancia


c1 = Configuracao()
c2 = Configuracao()
print(c1 is c2)   # True — mesma instância!
c1.debug = True
print(c2.debug)   # True — mudou nos dois!


# ─── OBSERVER — notificar múltiplos "ouvintes" ───
from typing import List, Callable

class EventEmitter:
    def __init__(self):
        self._listeners: dict[str, List[Callable]] = {}

    def on(self, evento: str, callback: Callable):
        self._listeners.setdefault(evento, []).append(callback)

    def emit(self, evento: str, *args, **kwargs):
        for cb in self._listeners.get(evento, []):
            cb(*args, **kwargs)


emitter = EventEmitter()
emitter.on("dados", lambda x: print(f"Listener 1: {x}"))
emitter.on("dados", lambda x: print(f"Listener 2: {x * 2}"))
emitter.emit("dados", 42)
# Listener 1: 42
# Listener 2: 84


# ─── FACTORY — criar objetos sem especificar a classe exata ───
from abc import ABC, abstractmethod

class Notificacao(ABC):
    @abstractmethod
    def enviar(self, mensagem: str): ...

class Email(Notificacao):
    def enviar(self, mensagem: str):
        print(f"[EMAIL] {mensagem}")

class SMS(Notificacao):
    def enviar(self, mensagem: str):
        print(f"[SMS] {mensagem}")

def criar_notificacao(tipo: str) -> Notificacao:
    mapa = {"email": Email, "sms": SMS}
    if tipo not in mapa:
        raise ValueError(f"Tipo '{tipo}' desconhecido.")
    return mapa[tipo]()

n = criar_notificacao("email")
n.enviar("Seu pedido foi aprovado!")   # [EMAIL] Seu pedido foi aprovado!
```

---

## 8. 🌐 Ambiente Python — venv, pip e pyproject

Gerenciar ambientes e dependências é fundamental em projetos reais.

```bash
# ─── Criar e usar ambiente virtual ───
python -m venv .venv                  # cria o ambiente em .venv/
.venv\Scripts\activate                # Windows — ativa o ambiente
source .venv/bin/activate             # macOS/Linux

pip install requests pandas           # instala no ambiente ativo
pip freeze > requirements.txt         # salva as dependências
pip install -r requirements.txt       # instala a partir do arquivo

deactivate                            # sai do ambiente virtual
```

```toml
# ─── pyproject.toml — formato moderno de configuração ───
[project]
name = "meu_projeto"
version = "1.0.0"
description = "Descrição do projeto"
requires-python = ">=3.10"
dependencies = [
    "requests>=2.28",
    "pandas>=1.5",
]

[project.optional-dependencies]
dev = ["pytest>=7.0", "black>=22.0"]

[tool.black]
line-length = 88
target-version = ["py310"]
```

```python
# ─── __init__.py — transformar pasta em pacote ───
# meu_pacote/
#   __init__.py
#   utils.py
#   models.py

# Em __init__.py:
from .utils import formatar_nome, limpar_texto
from .models import Usuario, Produto

__all__ = ["formatar_nome", "limpar_texto", "Usuario", "Produto"]

# Agora em outro arquivo:
from meu_pacote import Usuario, formatar_nome
```

---

## 9. ⚡ Async/Await — Programação Assíncrona

`asyncio` permite executar tarefas que esperam I/O (rede, disco) de
forma eficiente, sem travar o programa.

```python
import asyncio
import time

# ─── Função assíncrona ───
async def buscar_dados(url: str) -> str:
    print(f"Iniciando busca: {url}")
    await asyncio.sleep(1)   # simula espera de rede (não trava!)
    return f"Dados de {url}"

# ─── Executar em sequência (sem benefício) ───
async def em_sequencia():
    inicio = time.time()
    r1 = await buscar_dados("api.com/users")
    r2 = await buscar_dados("api.com/posts")
    print(f"Sequencial: {time.time() - inicio:.1f}s")  # ~2s

# ─── Executar em paralelo (com asyncio.gather) ───
async def em_paralelo():
    inicio = time.time()
    resultados = await asyncio.gather(
        buscar_dados("api.com/users"),
        buscar_dados("api.com/posts"),
        buscar_dados("api.com/comments"),
    )
    print(f"Paralelo: {time.time() - inicio:.1f}s")    # ~1s!
    for r in resultados:
        print(r)


asyncio.run(em_paralelo())


# ─── Usando com httpx (biblioteca HTTP assíncrona) ───
# import httpx
# async def get_github(user: str):
#     async with httpx.AsyncClient() as client:
#         resp = await client.get(f"https://api.github.com/users/{user}")
#         return resp.json()
```

---

## 10. 🗄️ Projeto Final — Arquitetura em Camadas

Um projeto bem estruturado separa responsabilidades em camadas.

```
projeto/
├── models/          ← dataclasses, entidades do domínio
│   ├── __init__.py
│   └── usuario.py
├── services/        ← regras de negócio
│   ├── __init__.py
│   └── auth.py
├── repositories/    ← acesso a dados (JSON, DB)
│   ├── __init__.py
│   └── usuario_repo.py
├── utils/           ← funções auxiliares
│   ├── __init__.py
│   └── validators.py
├── tests/           ← testes unitários
│   └── test_auth.py
└── main.py          ← ponto de entrada
```

```python
# models/usuario.py
from dataclasses import dataclass, field
from typing import List

@dataclass
class Usuario:
    id: int
    nome: str
    email: str
    senha_hash: str
    permissoes: List[str] = field(default_factory=list)

    def tem_permissao(self, perm: str) -> bool:
        return perm in self.permissoes or "admin" in self.permissoes


# repositories/usuario_repo.py
import json
from pathlib import Path
from models.usuario import Usuario

class UsuarioRepository:
    def __init__(self, caminho: str = "usuarios.json"):
        self.caminho = Path(caminho)
        self._dados: dict = {}
        self._carregar()

    def _carregar(self):
        if self.caminho.exists():
            with open(self.caminho, encoding="utf-8") as f:
                self._dados = json.load(f)

    def _salvar(self):
        with open(self.caminho, "w", encoding="utf-8") as f:
            json.dump(self._dados, f, ensure_ascii=False, indent=2)

    def salvar(self, usuario: Usuario):
        self._dados[str(usuario.id)] = vars(usuario)
        self._salvar()

    def buscar(self, user_id: int) -> Usuario | None:
        dados = self._dados.get(str(user_id))
        return Usuario(**dados) if dados else None
```
