# 🐍 Python Intermediário — Conteúdo

> **Pré-requisito:** Python Básico (classes, herança, try/except,
> arquivos, list comprehensions, *args/**kwargs).

---

## 1. 🔐 Encapsulamento — @property, Private e Protected

Encapsulamento protege os dados internos de uma classe, controlando
como eles são acessados e modificados de fora.

```
ACESSO            CONVENÇÃO PYTHON        SIGNIFICADO
─────────────────────────────────────────────────────
self.nome         nome sem underscore     Público (qualquer um acessa)
self._nome        um underscore           "Protegido" (aviso: interno)
self.__nome       dois underscores        Privado (Python altera o nome)
```

```python
class ContaBancaria:
    def __init__(self, titular: str, saldo_inicial: float):
        self.titular = titular       # público
        self._banco = "BancoX"       # protegido (convenção)
        self.__saldo = saldo_inicial  # privado (name mangling)

    # @property → transforma método em "atributo legível"
    @property
    def saldo(self) -> float:
        return self.__saldo

    # @saldo.setter → define como o "atributo" pode ser escrito
    @saldo.setter
    def saldo(self, valor: float):
        if valor < 0:
            raise ValueError("Saldo não pode ser negativo.")
        self.__saldo = valor

    def depositar(self, valor: float):
        if valor <= 0:
            raise ValueError("Valor deve ser positivo.")
        self.__saldo += valor

    def sacar(self, valor: float):
        if valor > self.__saldo:
            raise ValueError("Saldo insuficiente.")
        self.__saldo -= valor


conta = ContaBancaria("Luiz", 1000)
print(conta.saldo)      # 1000  ← via @property, não acessa __saldo
conta.depositar(500)
print(conta.saldo)      # 1500
conta.saldo = 2000      # funciona — vai pelo setter
# conta.__saldo         # AttributeError! Python renomeia para _ContaBancaria__saldo
```

---

## 2. ✨ Dunder Methods — Comportamento Personalizado

Dunder (double underscore) methods são métodos especiais que definem
como objetos se comportam em operações nativas do Python.

```python
class Vetor2D:
    def __init__(self, x: float, y: float):
        self.x = x
        self.y = y

    # Representação para desenvolvedores (repr())
    def __repr__(self) -> str:
        return f"Vetor2D({self.x}, {self.y})"

    # Representação legível para usuários (str())
    def __str__(self) -> str:
        return f"({self.x}, {self.y})"

    # Soma de vetores: v1 + v2
    def __add__(self, outro: "Vetor2D") -> "Vetor2D":
        return Vetor2D(self.x + outro.x, self.y + outro.y)

    # Subtração: v1 - v2
    def __sub__(self, outro: "Vetor2D") -> "Vetor2D":
        return Vetor2D(self.x - outro.x, self.y - outro.y)

    # Multiplicação por escalar: v * 3
    def __mul__(self, escalar: float) -> "Vetor2D":
        return Vetor2D(self.x * escalar, self.y * escalar)

    # Comprimento: len(v)
    def __len__(self) -> int:
        return 2  # vetor 2D tem sempre 2 componentes

    # Igualdade: v1 == v2
    def __eq__(self, outro: object) -> bool:
        if not isinstance(outro, Vetor2D):
            return NotImplemented
        return self.x == outro.x and self.y == outro.y

    # Magnitude ao chamar abs(v)
    def __abs__(self) -> float:
        return (self.x**2 + self.y**2) ** 0.5


v1 = Vetor2D(3, 4)
v2 = Vetor2D(1, 2)

print(v1)           # (3, 4)           ← __str__
print(repr(v1))     # Vetor2D(3, 4)    ← __repr__
print(v1 + v2)      # (4, 6)           ← __add__
print(v1 * 2)       # (6, 8)           ← __mul__
print(abs(v1))      # 5.0              ← __abs__
print(v1 == v2)     # False            ← __eq__
print(len(v1))      # 2                ← __len__
```

---

## 3. 🚨 Exceções Customizadas

Criar suas próprias exceções torna os erros da sua aplicação mais
claros e fáceis de tratar.

```python
# ─── Hierarquia de exceções customizadas ───
class AppError(Exception):
    """Exceção base da aplicação."""
    pass

class ErroValidacao(AppError):
    """Dados inválidos fornecidos."""
    def __init__(self, campo: str, mensagem: str):
        self.campo = campo
        self.mensagem = mensagem
        super().__init__(f"Erro no campo '{campo}': {mensagem}")

class ErroNaoEncontrado(AppError):
    """Recurso não encontrado."""
    def __init__(self, recurso: str, identificador):
        super().__init__(f"{recurso} com id={identificador} não encontrado.")

class ErroPermissao(AppError):
    """Operação não permitida."""
    pass


# ─── Usando as exceções ───
def buscar_usuario(user_id: int) -> dict:
    banco = {1: {"nome": "Ana"}, 2: {"nome": "Bob"}}
    if user_id not in banco:
        raise ErroNaoEncontrado("Usuário", user_id)
    return banco[user_id]

def criar_usuario(dados: dict):
    if "nome" not in dados or not dados["nome"].strip():
        raise ErroValidacao("nome", "não pode ser vazio")
    if len(dados.get("senha", "")) < 8:
        raise ErroValidacao("senha", "deve ter mínimo 8 caracteres")


try:
    usuario = buscar_usuario(99)
except ErroNaoEncontrado as e:
    print(f"404: {e}")
except AppError as e:
    print(f"Erro da aplicação: {e}")
```

---

## 4. 📊 CSV — Lendo e Escrevendo Tabelas

CSV (Comma-Separated Values) é o formato mais comum para dados tabulares.

```python
import csv

dados = [
    ["Nome", "Idade", "Cidade"],
    ["Ana", 25, "São Paulo"],
    ["Bob", 30, "Rio de Janeiro"],
    ["Carlos", 22, "Belo Horizonte"],
]

# ─── ESCREVER CSV ───
with open("pessoas.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerows(dados)

# ─── LER CSV ───
with open("pessoas.csv", "r", encoding="utf-8") as f:
    reader = csv.reader(f)
    cabecalho = next(reader)  # pula a primeira linha (cabeçalho)
    for linha in reader:
        nome, idade, cidade = linha
        print(f"{nome} tem {idade} anos e mora em {cidade}.")

# ─── DictWriter / DictReader (com dicionários — mais legível) ───
registros = [
    {"nome": "Diana", "nota": 9.5, "aprovada": True},
    {"nome": "Eduardo", "nota": 6.2, "aprovada": True},
    {"nome": "Flávia", "nota": 4.1, "aprovada": False},
]

with open("notas.csv", "w", newline="", encoding="utf-8") as f:
    campos = ["nome", "nota", "aprovada"]
    writer = csv.DictWriter(f, fieldnames=campos)
    writer.writeheader()
    writer.writerows(registros)

with open("notas.csv", "r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for linha in reader:
        print(linha["nome"], linha["nota"])  # chaves pelo nome da coluna!
```

---

## 5. 🎨 Decoradores — Modificando Funções

Um decorador é uma função que **envolve outra função**, adicionando
comportamento antes e/ou depois, sem modificar o código original.

```
   funcao_original
         ↓
   @meu_decorador
         ↓
   nova_funcao = meu_decorador(funcao_original)
```

```python
import time
from functools import wraps

# ─── Criando um decorador ───
def medir_tempo(func):
    @wraps(func)  # preserva o nome e docstring da função original
    def wrapper(*args, **kwargs):
        inicio = time.time()
        resultado = func(*args, **kwargs)       # chama a função original
        fim = time.time()
        print(f"{func.__name__} levou {fim - inicio:.4f}s")
        return resultado
    return wrapper

def registrar(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"→ Chamando {func.__name__} com args={args}, kwargs={kwargs}")
        resultado = func(*args, **kwargs)
        print(f"← {func.__name__} retornou {resultado}")
        return resultado
    return wrapper

# ─── Aplicando decoradores ───
@medir_tempo          # equivale a: calcular = medir_tempo(calcular)
@registrar
def calcular(n: int) -> int:
    """Calcula a soma de 0 até n."""
    return sum(range(n))

calcular(1_000_000)
```

---

## 6. ⚙️ Generators — Iteração Sob Demanda

Um generator produz valores **um de cada vez**, sob demanda,
sem carregar tudo na memória. Ideal para grandes conjuntos de dados.

```python
# Lista normal — cria TODOS os valores em memória de uma vez
lista = [n**2 for n in range(1_000_000)]  # usa ~8MB de RAM

# Generator — cria UN valor por vez, quando pedido
gen = (n**2 for n in range(1_000_000))   # usa ~128 bytes de RAM!

# ─── Função geradora com yield ───
def fibonacci():
    """Gera a sequência de Fibonacci infinitamente."""
    a, b = 0, 1
    while True:
        yield a        # pausa aqui e entrega o valor
        a, b = b, a + b

fib = fibonacci()
for _ in range(10):
    print(next(fib), end=" ")  # 0 1 1 2 3 5 8 13 21 34

# Generator com parâmetro
def contar_ate(n: int, passo: int = 1):
    atual = 0
    while atual <= n:
        yield atual
        atual += passo

for num in contar_ate(20, passo=3):
    print(num, end=" ")  # 0 3 6 9 12 15 18
```

---

## 7. 🔒 Context Managers — with Avançado

O `with` não serve apenas para arquivos! Qualquer objeto que implemente
`__enter__` e `__exit__` pode ser usado como context manager.

```python
from contextlib import contextmanager
import time

# ─── Criando context manager com classe ───
class Timer:
    """Mede o tempo de execução de um bloco de código."""

    def __enter__(self):
        self.inicio = time.time()
        return self  # disponível como 'as' no with

    def __exit__(self, tipo_exc, valor_exc, traceback):
        self.tempo = time.time() - self.inicio
        print(f"Tempo: {self.tempo:.4f}s")
        return False  # False = não suprime exceções


with Timer() as t:
    soma = sum(range(10_000_000))

print(f"Resultado: {soma}")
print(f"Durou: {t.tempo:.4f}s")

# ─── Criando com @contextmanager (mais simples!) ───
@contextmanager
def abrindo_arquivo(caminho: str, modo: str):
    print(f"Abrindo {caminho}...")
    arquivo = open(caminho, modo, encoding="utf-8")
    try:
        yield arquivo       # código do 'with' roda aqui
    finally:
        arquivo.close()
        print(f"Fechando {caminho}.")


with abrindo_arquivo("teste.txt", "w") as f:
    f.write("Conteúdo de teste")
```

---

## 8. 🏷️ Type Hints — Tipagem Estática

Type hints documentam os tipos esperados, mas **não os impõem em runtime**.
Ferramentas como mypy, Pylance e IDEs usam essas informações.

```python
from typing import Optional, Union, List, Dict, Tuple

# Tipos básicos
def saudacao(nome: str) -> str:
    return f"Olá, {nome}!"

# Optional → pode ser o tipo OU None
def buscar(id: int) -> Optional[str]:
    banco = {1: "Ana", 2: "Bob"}
    return banco.get(id)  # retorna None se não encontrar

# Union → pode ser um tipo OU outro
def processar(valor: Union[int, str]) -> str:
    return str(valor).upper()

# Coleções com tipos internos
def media(numeros: List[float]) -> float:
    return sum(numeros) / len(numeros)

def info_usuario(dados: Dict[str, str]) -> str:
    return f"{dados['nome']} — {dados['cidade']}"

# Tuple com tipos específicos
def coordenada() -> Tuple[float, float]:
    return (3.14, 2.71)

# Python 3.10+ — sintaxe moderna (sem import de typing)
def novo_buscar(id: int) -> str | None:   # | ao invés de Union
    ...
```

---

## 9. 📦 dataclasses — Classes de Dados Simplificadas

`dataclass` gera automaticamente `__init__`, `__repr__`, `__eq__` e mais.
Ideal para classes que são basicamente contêineres de dados.

```python
from dataclasses import dataclass, field
from typing import List

@dataclass
class Produto:
    nome: str
    preco: float
    estoque: int = 0  # valor padrão
    tags: List[str] = field(default_factory=list)  # lista mutável!

    def aplicar_desconto(self, percentual: float) -> "Produto":
        novo_preco = self.preco * (1 - percentual / 100)
        return Produto(self.nome, round(novo_preco, 2), self.estoque, self.tags)

    @property
    def disponivel(self) -> bool:
        return self.estoque > 0


p = Produto("Notebook", 3500.00, estoque=5, tags=["eletrônico", "tech"])
print(p)                    # Produto(nome='Notebook', preco=3500.0, ...)
print(p.disponivel)         # True
print(p == Produto("Notebook", 3500.00, 5, ["eletrônico", "tech"]))  # True!

p2 = p.aplicar_desconto(10)
print(p2.preco)             # 3150.0

@dataclass(frozen=True)     # frozen=True → imutável (como named tuple)
class Ponto:
    x: float
    y: float
```

---

## 10. 🧩 ABCs — Classes Abstratas e Interfaces

Uma **classe abstrata** define um contrato: as subclasses são obrigadas
a implementar certos métodos.

```python
from abc import ABC, abstractmethod

class FormaGeometrica(ABC):
    """Classe base abstrata para formas geométricas."""

    @abstractmethod
    def area(self) -> float:
        """Deve ser implementado pelas subclasses."""
        ...

    @abstractmethod
    def perimetro(self) -> float:
        ...

    def descricao(self) -> str:
        return f"Área: {self.area():.2f} | Perímetro: {self.perimetro():.2f}"


class Circulo(FormaGeometrica):
    def __init__(self, raio: float):
        self.raio = raio

    def area(self) -> float:
        return 3.14159 * self.raio ** 2

    def perimetro(self) -> float:
        return 2 * 3.14159 * self.raio


class Retangulo(FormaGeometrica):
    def __init__(self, largura: float, altura: float):
        self.largura = largura
        self.altura = altura

    def area(self) -> float:
        return self.largura * self.altura

    def perimetro(self) -> float:
        return 2 * (self.largura + self.altura)


# FormaGeometrica()  # TypeError — não pode instanciar classe abstrata!

c = Circulo(5)
r = Retangulo(4, 6)
print(c.descricao())  # Área: 78.54 | Perímetro: 31.42
print(r.descricao())  # Área: 24.00 | Perímetro: 20.00

# Polimorfismo — trata todas as formas da mesma forma!
formas = [Circulo(3), Retangulo(2, 5), Circulo(7)]
total_area = sum(f.area() for f in formas)
```
