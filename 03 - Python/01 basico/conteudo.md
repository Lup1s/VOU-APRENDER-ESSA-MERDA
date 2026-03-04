# 🐍 Python Básico — Conteúdo

> **Pré-requisito:** Módulo 1 (Lógica de Programação) completo.
> Variáveis, `if/else`, `for/while`, funções e listas básicas **não** serão
> revisados aqui — partimos do zero no que é exclusivo do Python.

---

## 1. 🧱 Classes e Objetos — O que é POO?

**Programação Orientada a Objetos (POO)** é uma forma de organizar código
agrupando dados e comportamentos em uma estrutura chamada **classe**.

Pense assim:
- Uma **classe** é o molde/planta (ex: planta de uma casa)
- Um **objeto** é o produto feito a partir do molde (ex: a casa construída)
- Você pode criar muitas casas a partir da mesma planta!

```
        CLASSE                    OBJETOS (instâncias)
   ┌─────────────┐
   │   Cachorro  │  →  rex = Cachorro("Rex", "Labrador")
   │─────────────│  →  bolt = Cachorro("Bolt", "Dálmata")
   │  nome       │  →  lola = Cachorro("Lola", "Poodle")
   │  raça       │
   │─────────────│
   │  latir()    │  ← mesmo método, cada objeto tem seus dados
   │  comer()    │
   └─────────────┘
```

### Sintaxe Básica

```python
class Cachorro:
    # __init__ = construtor: roda AUTOMATICAMENTE ao criar o objeto
    # self = referência ao próprio objeto (sempre o 1º parâmetro)
    def __init__(self, nome: str, raca: str):
        self.nome = nome   # atributo de instância
        self.raca = raca   # atributo de instância

    def latir(self) -> str:
        return f"{self.nome} diz: Au au!"

    def apresentar(self) -> str:
        return f"Sou {self.nome}, um {self.raca}."


# Criando objetos
rex = Cachorro("Rex", "Labrador")
bolt = Cachorro("Bolt", "Dálmata")

print(rex.latir())        # Rex diz: Au au!
print(bolt.apresentar())  # Sou Bolt, um Dálmata.
print(rex.nome)           # Rex  ← acessando atributo direto
```

### Atributos de Classe vs. Atributos de Instância

```python
class Contador:
    total = 0  # atributo de CLASSE — compartilhado por todos os objetos

    def __init__(self, nome: str):
        self.nome = nome        # atributo de INSTÂNCIA — único por objeto
        Contador.total += 1     # incrementa o contador da classe

c1 = Contador("A")
c2 = Contador("B")
c3 = Contador("C")

print(Contador.total)  # 3 — quantos objetos foram criados
print(c1.nome)         # A
```

---

## 2. 🔗 Herança — Reutilizando e Especializando

Herança permite que uma classe **filha** herde tudo de uma classe **pai**
e ainda adicione ou sobrescreva comportamentos.

```
        Animal (pai)
       ┌─────────────┐
       │ nome        │
       │ respirar()  │
       └──────┬──────┘
              │ herda
    ┌─────────┴──────────┐
    │                    │
  Cachorro             Peixe
  latir()              nadar()
  ← também tem         ← também tem
    respirar()!          respirar()!
```

```python
class Animal:
    def __init__(self, nome: str):
        self.nome = nome

    def respirar(self):
        print(f"{self.nome} está respirando.")

    def apresentar(self):
        print(f"Sou {self.nome}.")


class Cachorro(Animal):        # ← (Animal) significa que herda de Animal
    def __init__(self, nome: str, raca: str):
        super().__init__(nome)  # ← chama o __init__ do pai (essencial!)
        self.raca = raca

    def latir(self):
        print(f"{self.nome} diz: Au au!")

    # SOBRESCRITA: muda o comportamento do método do pai
    def apresentar(self):
        print(f"Sou {self.nome}, um {self.raca}.")


class Peixe(Animal):
    def nadar(self):
        print(f"{self.nome} está nadando.")


rex = Cachorro("Rex", "Labrador")
rex.respirar()    # Herdado de Animal: Rex está respirando.
rex.latir()       # Próprio: Rex diz: Au au!
rex.apresentar()  # Sobrescrito: Sou Rex, um Labrador.

nemo = Peixe("Nemo")
nemo.respirar()   # Herdado: Nemo está respirando.
nemo.nadar()      # Próprio: Nemo está nadando.
```

---

## 3. ⚠️ Tratamento de Erros — try / except

Erros em Python são chamados de **exceções**. Sem tratamento, elas
encerram o programa. Com `try/except`, você controla o que acontece.

```python
# SEM tratamento — programa crasha!
numero = int(input("Digite um número: "))  # usuário digita "abc" → ERRO!

# COM tratamento — programa continua
try:
    numero = int(input("Digite um número: "))
    resultado = 10 / numero
    print(f"Resultado: {resultado}")

except ValueError:
    print("Erro: você não digitou um número válido.")

except ZeroDivisionError:
    print("Erro: não é possível dividir por zero.")

except Exception as e:
    print(f"Erro inesperado: {e}")

else:
    # Roda SOMENTE se NÃO houve exceção no try
    print("Operação bem-sucedida!")

finally:
    # Roda SEMPRE, com ou sem erro
    print("Execução finalizada.")
```

### Exceções Comuns

| Exceção | Quando ocorre |
|---------|---------------|
| `ValueError` | Valor inválido para conversão (`int("abc")`) |
| `TypeError` | Tipos incompatíveis (`"a" + 1`) |
| `ZeroDivisionError` | Divisão por zero |
| `IndexError` | Índice fora do range da lista |
| `KeyError` | Chave inexistente em dicionário |
| `FileNotFoundError` | Arquivo não encontrado |
| `AttributeError` | Objeto não tem o atributo/método |

### Levantando Exceções com `raise`

```python
def calcular_raiz(numero: float) -> float:
    if numero < 0:
        raise ValueError(f"Não existe raiz de número negativo: {numero}")
    return numero ** 0.5

try:
    print(calcular_raiz(-4))
except ValueError as e:
    print(f"Erro: {e}")
```

---

## 4. 📁 Arquivos — Leitura e Escrita de Texto

Python facilita muito o trabalho com arquivos. O jeito mais seguro
é usar o `with` — ele fecha o arquivo automaticamente ao sair do bloco.

```python
# ─── ESCREVER ───
with open("notas.txt", "w", encoding="utf-8") as arquivo:
    arquivo.write("Linha 1\n")
    arquivo.write("Linha 2\n")
    arquivo.writelines(["Linha 3\n", "Linha 4\n"])

# ─── LER tudo de uma vez ───
with open("notas.txt", "r", encoding="utf-8") as arquivo:
    conteudo = arquivo.read()
    print(conteudo)

# ─── LER linha por linha ───
with open("notas.txt", "r", encoding="utf-8") as arquivo:
    for linha in arquivo:
        print(linha.strip())  # .strip() remove o \n do final

# ─── ADICIONAR ao final (não apaga o existente) ───
with open("notas.txt", "a", encoding="utf-8") as arquivo:
    arquivo.write("Linha 5 — adicionada depois\n")
```

### Modos de Abertura

| Modo | Significado |
|------|-------------|
| `"r"` | Leitura (padrão). Erro se não existir. |
| `"w"` | Escrita. **Apaga** o conteúdo existente! |
| `"a"` | Append. Adiciona ao final. |
| `"x"` | Criação exclusiva. Erro se já existir. |
| `"rb"`, `"wb"` | Binário (imagens, PDFs, etc.) |

---

## 5. 📦 JSON — Salvar e Carregar Dados

JSON é o formato mais usado para salvar e trocar dados estruturados.
Python tem o módulo `json` na biblioteca padrão.

```python
import json

dados = {
    "nome": "Luiz",
    "idade": 20,
    "linguagens": ["Python", "JavaScript"],
    "ativo": True
}

# ─── SALVAR (serializar) ───
with open("dados.json", "w", encoding="utf-8") as f:
    json.dump(dados, f, ensure_ascii=False, indent=4)
# ensure_ascii=False → salva acentos corretamente
# indent=4 → formata o JSON com indentação (legível)

# ─── CARREGAR (desserializar) ───
with open("dados.json", "r", encoding="utf-8") as f:
    dados_carregados = json.load(f)

print(dados_carregados["nome"])          # Luiz
print(dados_carregados["linguagens"])    # ['Python', 'JavaScript']

# ─── JSON como string (sem arquivo) ───
texto_json = json.dumps(dados, ensure_ascii=False)  # dict → string
dados_de_volta = json.loads(texto_json)              # string → dict
```

---

## 6. 🔄 List Comprehensions — Listas em uma Linha

List comprehensions são uma forma Pythônica de criar listas de forma
concisa e legível. Substituem loops `for` que apenas constroem listas.

```python
# FORMA TRADICIONAL:
quadrados = []
for n in range(1, 6):
    quadrados.append(n ** 2)

# COM LIST COMPREHENSION (equivalente, mais curto):
quadrados = [n ** 2 for n in range(1, 6)]
# [1, 4, 9, 16, 25]

# COM FILTRO (if no final):
pares = [n for n in range(20) if n % 2 == 0]
# [0, 2, 4, 6, 8, 10, 12, 14, 16, 18]

# COM TRANSFORMAÇÃO E FILTRO:
nomes = ["ana", "bob", "carlos", "diana"]
longos_maiusculos = [n.upper() for n in nomes if len(n) > 3]
# ['CARLOS', 'DIANA']

# DICT COMPREHENSION — mesma ideia para dicionários:
quadrados_dict = {n: n**2 for n in range(1, 6)}
# {1: 1, 2: 4, 3: 9, 4: 16, 5: 25}

# SET COMPREHENSION — para conjuntos (sem duplicatas):
letras = {letra for letra in "abracadabra"}
# {'a', 'b', 'r', 'c', 'd'}
```

---

## 7. 🗂️ os e pathlib — Manipulando Arquivos e Pastas

```python
import os
from pathlib import Path

# ─── os.path (forma clássica) ───
caminho = os.path.join("pasta", "subpasta", "arquivo.txt")
print(os.path.exists(caminho))    # True/False
print(os.path.isfile(caminho))    # é arquivo?
print(os.path.isdir("pasta"))     # é pasta?
print(os.getcwd())                # pasta de trabalho atual

# listar arquivos de uma pasta
for item in os.listdir("."):
    print(item)

# ─── pathlib (forma moderna — recomendada) ───
p = Path("pasta") / "subpasta" / "arquivo.txt"
# O operador / constrói caminhos de forma intuitiva!

print(p.exists())           # True/False
print(p.name)               # "arquivo.txt"
print(p.stem)               # "arquivo" (sem extensão)
print(p.suffix)             # ".txt"
print(p.parent)             # Path("pasta/subpasta")

# Criar pasta (e pais se necessário)
Path("nova_pasta/sub").mkdir(parents=True, exist_ok=True)

# Listar arquivos .py no diretório atual
for py_file in Path(".").glob("*.py"):
    print(py_file)
```

---

## 8. 📅 datetime e random — Módulos Essenciais

### datetime — Datas e Horários

```python
from datetime import date, datetime, timedelta

hoje = date.today()
agora = datetime.now()

print(hoje)             # 2025-01-15
print(agora)            # 2025-01-15 14:32:07.123456
print(agora.year)       # 2025
print(agora.month)      # 1
print(agora.strftime("%d/%m/%Y %H:%M"))  # 15/01/2025 14:32

# Aritmética com datas
ontem = hoje - timedelta(days=1)
daqui_a_semana = hoje + timedelta(weeks=1)

nascimento = date(2000, 6, 15)
diferenca = hoje - nascimento
print(f"Idade aproximada: {diferenca.days // 365} anos")
```

### random — Números Aleatórios

```python
import random

# Número inteiro aleatório entre 1 e 10 (inclusivo)
dado = random.randint(1, 6)

# Número float entre 0.0 e 1.0
prob = random.random()

# Escolher um item aleatório de uma lista
frutas = ["maçã", "banana", "laranja", "uva"]
sorteada = random.choice(frutas)

# Embaralhar uma lista (in-place, modifica a original)
random.shuffle(frutas)

# Escolher N itens sem repetição
amostra = random.sample(frutas, k=2)

# Semente (seed) — para resultados reproduzíveis
random.seed(42)
print(random.randint(1, 100))  # sempre 52 com seed=42
```

---

## 9. 📬 *args e **kwargs — Funções Flexíveis

`*args` e `**kwargs` permitem criar funções que aceitam qualquer
quantidade de argumentos.

```python
# *args — captura argumentos posicionais extras como TUPLA
def somar(*args: float) -> float:
    """Soma qualquer quantidade de números."""
    return sum(args)

print(somar(1, 2))           # 3
print(somar(1, 2, 3, 4, 5))  # 15
print(somar())               # 0

# **kwargs — captura argumentos nomeados extras como DICT
def criar_perfil(nome: str, **kwargs) -> dict:
    """Cria um dicionário de perfil com campos opcionais."""
    perfil = {"nome": nome}
    perfil.update(kwargs)
    return perfil

print(criar_perfil("Luiz"))
# {'nome': 'Luiz'}

print(criar_perfil("Ana", idade=25, cidade="SP", profissao="Dev"))
# {'nome': 'Ana', 'idade': 25, 'cidade': 'SP', 'profissao': 'Dev'}

# Combinando tudo
def funcao_completa(obrigatorio, *args, **kwargs):
    print(f"Obrigatório: {obrigatorio}")
    print(f"Extras posicionais: {args}")
    print(f"Extras nomeados: {kwargs}")

funcao_completa("A", "B", "C", chave1="X", chave2="Y")
# Obrigatório: A
# Extras posicionais: ('B', 'C')
# Extras nomeados: {'chave1': 'X', 'chave2': 'Y'}

# Desempacotando com * e **
numeros = [1, 2, 3]
print(somar(*numeros))  # equivale a somar(1, 2, 3)

config = {"chave1": "X", "chave2": "Y"}
funcao_completa("A", **config)  # passa como kwargs
```
