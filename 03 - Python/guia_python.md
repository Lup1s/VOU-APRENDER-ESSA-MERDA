# 🐍 Python — Guia de Estudos (Módulo 3)

> ⚠️ **Pré-requisito:** Este módulo assume que você já completou o
> **Módulo 1 — Lógica de Programação**. Variáveis, condicionais,
> loops, funções e listas básicas NÃO serão repetidos aqui.
>
> O foco agora são os recursos **exclusivos do Python** — as
> ferramentas que tornam a linguagem poderosa no mundo real.

---

## 📌 Índice

1. [Orientação a Objetos (POO)](#1--orientação-a-objetos-poo)
2. [Tratamento de Erros](#2--tratamento-de-erros)
3. [Arquivos — Leitura e Escrita](#3--arquivos--leitura-e-escrita)
4. [Módulos e Bibliotecas Padrão](#4--módulos-e-bibliotecas-padrão)
5. [Recursos Avançados da Linguagem](#5--recursos-avançados-da-linguagem)
6. [Ambiente Python — pip e venv](#6--ambiente-python--pip-e-venv)
7. [Type Hints — Tipagem Estática](#7--type-hints--tipagem-estática)

---

## 1. 🧱 Orientação a Objetos (POO)

POO é uma forma de organizar código agrupando **dados** (atributos)
e **comportamentos** (métodos) em uma estrutura chamada **classe**.

### Criando uma Classe

```python
class Pessoa:
    # __init__ é o construtor — roda ao criar o objeto
    def __init__(self, nome: str, idade: int):
        self.nome = nome      # atributo de instância
        self.idade = idade

    def apresentar(self) -> str:
        return f"Olá, sou {self.nome} e tenho {self.idade} anos."

    def fazer_aniversario(self):
        self.idade += 1
        print(f"Parabéns {self.nome}! Agora tem {self.idade} anos.")


# Criar objetos (instâncias) da classe
p1 = Pessoa("Luiz", 20)
p2 = Pessoa("Ana", 25)

print(p1.apresentar())   # Olá, sou Luiz e tenho 20 anos.
p1.fazer_aniversario()   # Parabéns Luiz! Agora tem 21 anos.
```

### Herança — Reutilizando e Especializando

```python
class Animal:
    def __init__(self, nome: str):
        self.nome = nome

    def falar(self) -> str:
        return "..."   # comportamento genérico


class Cachorro(Animal):   # Cachorro HERDA de Animal
    def falar(self) -> str:
        return "Au au!"   # sobrescreve o método (polimorfismo)

    def buscar(self, objeto: str):
        print(f"{self.nome} buscou o(a) {objeto}!")


class Gato(Animal):
    def falar(self) -> str:
        return "Miau!"


animais = [Cachorro("Rex"), Gato("Whiskers"), Cachorro("Bolt")]

for animal in animais:
    print(f"{animal.nome}: {animal.falar()}")
# Rex: Au au!
# Whiskers: Miau!
# Bolt: Au au!
```

### Métodos Especiais (Dunder Methods)

```python
class Vetor:
    def __init__(self, x: float, y: float):
        self.x = x
        self.y = y

    def __str__(self) -> str:
        # define o que print() exibe
        return f"Vetor({self.x}, {self.y})"

    def __repr__(self) -> str:
        # representação técnica (usada no console)
        return f"Vetor(x={self.x}, y={self.y})"

    def __add__(self, outro: "Vetor") -> "Vetor":
        # define o operador +
        return Vetor(self.x + outro.x, self.y + outro.y)

    def __len__(self) -> int:
        # define len() — retorna magnitude inteira aqui
        return int((self.x**2 + self.y**2) ** 0.5)


v1 = Vetor(3, 4)
v2 = Vetor(1, 2)
print(v1)         # Vetor(3, 4)
print(v1 + v2)    # Vetor(4, 6)
print(len(v1))    # 5
```

### Encapsulamento — Atributos Privados

```python
class ContaBancaria:
    def __init__(self, saldo_inicial: float):
        self.__saldo = saldo_inicial   # __ = privado (convenção)

    def depositar(self, valor: float):
        if valor > 0:
            self.__saldo += valor

    def sacar(self, valor: float) -> bool:
        if 0 < valor <= self.__saldo:
            self.__saldo -= valor
            return True
        print("Saldo insuficiente!")
        return False

    @property
    def saldo(self) -> float:
        return self.__saldo   # acesso controlado (somente leitura)


conta = ContaBancaria(1000)
conta.depositar(500)
conta.sacar(200)
print(conta.saldo)     # 1300
# conta.__saldo        # ❌ AttributeError — privado!
```

---

## 2. ⚠️ Tratamento de Erros

Erros em Python são chamados de **exceções**. Em vez de o programa
travar, você pode capturá-las e decidir o que fazer.

### try / except / else / finally

```python
def dividir(a: float, b: float) -> float:
    try:
        resultado = a / b
    except ZeroDivisionError:
        print("Erro: divisão por zero!")
        return 0
    except TypeError as e:
        print(f"Tipo inválido: {e}")
        return 0
    else:
        # só executa se NÃO houve exceção
        print("Divisão realizada com sucesso.")
        return resultado
    finally:
        # SEMPRE executa, com ou sem erro
        print("Operação finalizada.")


dividir(10, 2)    # sucesso
dividir(10, 0)    # ZeroDivisionError capturado
dividir(10, "a")  # TypeError capturado
```

### Exceções Embutidas Mais Comuns

| Exceção             | Quando ocorre                          |
|---------------------|----------------------------------------|
| `ValueError`        | Valor inválido para o tipo esperado    |
| `TypeError`         | Tipo errado passado para uma operação  |
| `IndexError`        | Índice fora do range de uma lista      |
| `KeyError`          | Chave não existe em um dicionário      |
| `FileNotFoundError` | Arquivo não encontrado                 |
| `ZeroDivisionError` | Divisão por zero                       |
| `AttributeError`    | Atributo/método não existe no objeto   |

### Criando Exceções Personalizadas

```python
class SaldoInsuficienteError(Exception):
    def __init__(self, saldo: float, valor: float):
        self.saldo = saldo
        self.valor = valor
        super().__init__(
            f"Saldo insuficiente! Tentou sacar R${valor:.2f} "
            f"mas só tem R${saldo:.2f}."
        )


def sacar(saldo: float, valor: float) -> float:
    if valor > saldo:
        raise SaldoInsuficienteError(saldo, valor)
    return saldo - valor


try:
    sacar(100, 250)
except SaldoInsuficienteError as e:
    print(e)
# Saldo insuficiente! Tentou sacar R$250.00 mas só tem R$100.00.
```

---

## 3. 📁 Arquivos — Leitura e Escrita

### Lendo e Escrevendo Arquivos de Texto

```python
# Escrever em um arquivo (cria se não existir, sobrescreve se existir)
with open("notas.txt", "w", encoding="utf-8") as arquivo:
    arquivo.write("Alice: 9.5\n")
    arquivo.write("Bruno: 7.0\n")
    arquivo.write("Carlos: 8.3\n")

# Ler o arquivo inteiro
with open("notas.txt", "r", encoding="utf-8") as arquivo:
    conteudo = arquivo.read()
    print(conteudo)

# Ler linha por linha (eficiente para arquivos grandes)
with open("notas.txt", "r", encoding="utf-8") as arquivo:
    for linha in arquivo:
        print(linha.strip())   # strip() remove o \n

# Adicionar ao final sem sobrescrever (modo "a" de append)
with open("notas.txt", "a", encoding="utf-8") as arquivo:
    arquivo.write("Diana: 9.8\n")
```

> 💡 O bloco `with` garante que o arquivo seja fechado automaticamente,
> mesmo se ocorrer um erro. **Sempre use `with`.**

### Trabalhando com JSON

```python
import json

dados = {
    "nome": "Luiz",
    "idade": 20,
    "linguagens": ["Python", "JavaScript"],
    "ativo": True
}

# Salvar em JSON
with open("dados.json", "w", encoding="utf-8") as f:
    json.dump(dados, f, ensure_ascii=False, indent=4)

# Carregar do JSON
with open("dados.json", "r", encoding="utf-8") as f:
    carregado = json.load(f)

print(carregado["nome"])          # Luiz
print(carregado["linguagens"])    # ['Python', 'JavaScript']
```

### Trabalhando com CSV

```python
import csv

alunos = [
    ["nome", "nota", "situacao"],
    ["Alice", 9.5, "Aprovado"],
    ["Bruno", 4.8, "Reprovado"],
    ["Carlos", 7.0, "Aprovado"],
]

# Escrever CSV
with open("alunos.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerows(alunos)

# Ler CSV como dicionários (cabeçalho vira as chaves)
with open("alunos.csv", "r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for linha in reader:
        print(f"{linha['nome']} → {linha['situacao']}")
```

---

## 4. 📦 Módulos e Bibliotecas Padrão

Módulos são arquivos Python que você pode importar para reutilizar código.

### Bibliotecas Mais Úteis do Python Padrão

```python
import os           # sistema operacional
import sys          # interpretador Python
import math         # funções matemáticas
import random       # números aleatórios
import datetime     # datas e horas
from pathlib import Path   # caminhos de arquivo (moderno)
```

### `os` e `pathlib` — Navegando no Sistema de Arquivos

```python
import os
from pathlib import Path

# pathlib (forma moderna e recomendada)
pasta = Path("meus_arquivos")
pasta.mkdir(exist_ok=True)   # cria a pasta (sem erro se já existir)

arquivo = pasta / "dados.txt"   # / para montar caminhos!
arquivo.write_text("Olá!\n", encoding="utf-8")

print(arquivo.exists())      # True
print(arquivo.stem)          # dados (nome sem extensão)
print(arquivo.suffix)        # .txt
print(arquivo.parent)        # meus_arquivos

# Listar todos os .py na pasta atual
for py in Path(".").glob("*.py"):
    print(py.name)
```

### `datetime` — Datas e Horas

```python
from datetime import datetime, date, timedelta

agora = datetime.now()
print(agora.strftime("%d/%m/%Y %H:%M:%S"))   # 03/03/2026 14:30:00

hoje = date.today()
nascimento = date(2005, 7, 15)
idade = (hoje - nascimento).days // 365
print(f"Idade: {idade} anos")

# Adicionar tempo
amanha = agora + timedelta(days=1)
semana_que_vem = agora + timedelta(weeks=1)
```

### `random` — Aleatoriedade

```python
import random

print(random.randint(1, 10))          # inteiro aleatório entre 1 e 10
print(random.choice(["a", "b", "c"])) # elemento aleatório da lista
print(random.random())                 # float entre 0.0 e 1.0

lista = [1, 2, 3, 4, 5]
random.shuffle(lista)                  # embaralha a lista no lugar
print(lista)

amostra = random.sample(lista, 3)     # 3 elementos sem repetição
```

### `math` — Matemática

```python
import math

print(math.sqrt(25))       # 5.0 — raiz quadrada
print(math.ceil(4.2))      # 5  — arredondar para cima
print(math.floor(4.9))     # 4  — arredondar para baixo
print(math.pi)             # 3.141592653589793
print(math.factorial(5))   # 120
print(math.log(100, 10))   # 2.0 — logaritmo base 10
```

### Criando Seus Próprios Módulos

```python
# arquivo: calculadora.py
def somar(a, b):
    return a + b

def subtrair(a, b):
    return a - b

PI = 3.14159
```

```python
# arquivo: main.py (mesmo diretório)
import calculadora

print(calculadora.somar(10, 5))    # 15
print(calculadora.PI)              # 3.14159

# Importar apenas o que precisa
from calculadora import somar, PI
print(somar(3, 7))   # 10
```

---

## 5. ✨ Recursos Avançados da Linguagem

### List Comprehensions — Listas em Uma Linha

```python
# Forma longa (loop tradicional)
quadrados = []
for i in range(1, 6):
    quadrados.append(i ** 2)

# Forma compacta (list comprehension)
quadrados = [i ** 2 for i in range(1, 6)]
print(quadrados)   # [1, 4, 9, 16, 25]

# Com filtro
pares = [i for i in range(1, 11) if i % 2 == 0]
print(pares)   # [2, 4, 6, 8, 10]

# Dict comprehension — mesmo conceito para dicionários
nomes = ["alice", "bruno", "carlos"]
tamanhos = {nome: len(nome) for nome in nomes}
print(tamanhos)   # {'alice': 5, 'bruno': 5, 'carlos': 6}
```

### Generators — Listas "Preguiçosas"

```python
# Uma lista cria TODOS os elementos na memória de uma vez
lista_grande = [i ** 2 for i in range(1_000_000)]   # usa ~8MB de RAM

# Um generator cria UM elemento por vez — muito mais eficiente!
gen = (i ** 2 for i in range(1_000_000))   # usa quase nada de RAM

print(next(gen))   # 0
print(next(gen))   # 1
print(next(gen))   # 4

# Função geradora com yield
def fibonacci():
    a, b = 0, 1
    while True:
        yield a          # pausa aqui, entrega o valor, retoma depois
        a, b = b, a + b

fib = fibonacci()
for _ in range(8):
    print(next(fib), end=" ")   # 0 1 1 2 3 5 8 13
```

### Decorators — Modificando Funções

```python
import time

# Um decorator é uma função que envolve outra função
def medir_tempo(funcao):
    def wrapper(*args, **kwargs):
        inicio = time.time()
        resultado = funcao(*args, **kwargs)
        fim = time.time()
        print(f"{funcao.__name__} levou {fim - inicio:.4f}s")
        return resultado
    return wrapper


@medir_tempo   # açúcar sintático para: somar = medir_tempo(somar)
def somar_tudo(n):
    return sum(range(n))


somar_tudo(1_000_000)   # somar_tudo levou 0.0231s
```

### Context Managers — Criando seu Próprio `with`

```python
from contextlib import contextmanager

@contextmanager
def temporizador(nome: str):
    print(f"⏱ Iniciando: {nome}")
    inicio = time.time()
    yield   # pausa aqui — o bloco with executa agora
    duracao = time.time() - inicio
    print(f"✅ {nome} finalizado em {duracao:.3f}s")


with temporizador("Processamento"):
    time.sleep(0.5)
    # ... código que você quer medir ...
# ⏱ Iniciando: Processamento
# ✅ Processamento finalizado em 0.501s
```

### `*args` e `**kwargs` — Argumentos Dinâmicos

```python
# *args — recebe qualquer número de argumentos posicionais
def somar(*numeros):
    return sum(numeros)

print(somar(1, 2, 3))         # 6
print(somar(10, 20, 30, 40))  # 100


# **kwargs — recebe qualquer número de argumentos nomeados
def criar_perfil(**dados):
    for chave, valor in dados.items():
        print(f"  {chave}: {valor}")

criar_perfil(nome="Luiz", idade=20, cidade="SP", linguagem="Python")
```

---

## 6. 🔧 Ambiente Python — pip e venv

### Por que usar Ambientes Virtuais?

Sem um ambiente virtual, todos os seus projetos compartilham as
mesmas bibliotecas. Isso causa conflitos de versão.
Com `venv`, cada projeto tem suas próprias dependências isoladas.

```bash
# 1. Criar o ambiente virtual (dentro da pasta do projeto)
python -m venv venv

# 2. Ativar (Windows PowerShell)
.\venv\Scripts\Activate.ps1

# 2. Ativar (Linux/macOS)
source venv/bin/activate

# 3. Instalar bibliotecas (agora ficam isoladas no projeto)
pip install requests
pip install pandas numpy

# 4. Salvar as dependências do projeto
pip freeze > requirements.txt

# 5. Instalar dependências em outra máquina
pip install -r requirements.txt

# 6. Desativar o ambiente
deactivate
```

### `requirements.txt` — Exemplo Real

```
requests==2.31.0
pandas==2.1.4
numpy==1.26.3
python-dotenv==1.0.0
```

### `pip` — Gerenciador de Pacotes

```bash
pip install nome_pacote        # instalar
pip uninstall nome_pacote      # desinstalar
pip list                       # listar instalados
pip show requests              # detalhes de um pacote
pip install --upgrade requests # atualizar
```

---

## 7. 🏷️ Type Hints — Tipagem Estática

Python é dinamicamente tipado, mas você pode **anotar os tipos**
para deixar o código mais claro e detectar erros antes de rodar.

```python
# Sem type hints (funciona, mas não fica claro)
def processar(dados, multiplicador):
    return [x * multiplicador for x in dados]


# Com type hints (muito mais claro!)
def processar(dados: list[float], multiplicador: float) -> list[float]:
    return [x * multiplicador for x in dados]


# Variáveis
nome: str = "Luiz"
idade: int = 20
ativo: bool = True
notas: list[float] = [9.5, 8.0, 7.3]
info: dict[str, int] = {"python": 3, "js": 1}
```

### `Optional` e `Union`

```python
from typing import Optional, Union

# Optional[X] = X ou None
def buscar_usuario(id: int) -> Optional[dict]:
    if id == 1:
        return {"nome": "Luiz"}
    return None   # pode retornar None!


# Union[X, Y] = X ou Y
def exibir(valor: Union[int, float, str]) -> str:
    return str(valor)

# Python 3.10+ — sintaxe mais limpa com |
def exibir(valor: int | float | str) -> str:
    return str(valor)
```

### Dataclasses — Classes com Type Hints de Forma Fácil

```python
from dataclasses import dataclass, field

@dataclass
class Produto:
    nome: str
    preco: float
    estoque: int = 0                      # valor padrão
    categorias: list[str] = field(default_factory=list)

    def aplicar_desconto(self, pct: float) -> None:
        self.preco *= (1 - pct / 100)

    def __str__(self) -> str:
        return f"{self.nome} — R${self.preco:.2f}"


p = Produto("Notebook", 3500.00, estoque=10)
p.aplicar_desconto(10)
print(p)   # Notebook — R$3150.00
```

---

## 📚 Recursos

- [Documentação oficial (PT-BR)](https://docs.python.org/pt-br/3/)
- [Real Python](https://realpython.com/) — tutoriais avançados em inglês
- [Python para Zumbis (YouTube)](https://www.youtube.com/playlist?list=PLUukMN0DTKCtbzhbYe_jqhtE9cj4nt4fF)
- [Fluent Python (livro)](https://www.oreilly.com/library/view/fluent-python-2nd/9781492056348/) — referência para Python avançado
