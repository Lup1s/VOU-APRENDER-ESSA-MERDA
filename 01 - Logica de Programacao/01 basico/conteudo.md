# 🟢 Nível Básico — Lógica de Programação

> Aqui começa tudo. Não pule nada, não tenha pressa.
> Cada conceito abaixo é a base do próximo.

---

## 1. O que é um Algoritmo?

Um **algoritmo** é simplesmente uma **sequência de passos** para resolver um problema.

Você já usa algoritmos no dia a dia sem perceber:

> **Algoritmo para fazer miojo:**
> 1. Ferva água
> 2. Coloque o macarrão na água fervente
> 3. Espere 3 minutos
> 4. Escorra a água
> 5. Adicione o tempero
> 6. Misture e sirva

Um programa de computador nada mais é do que um algoritmo escrito em uma linguagem
que o computador entende.

### Características de um bom algoritmo
- **Finito** → tem início e fim (não fica rodando para sempre)
- **Claro** → cada passo é bem definido, sem ambiguidade
- **Eficaz** → resolve o problema que se propõe a resolver

---

## 2. Variáveis

Uma **variável** é um espaço na memória do computador onde você guarda um valor.
Pense nela como uma **caixinha com uma etiqueta**.

```
┌─────────────┐      ┌─────────────┐      ┌─────────────┐
│    nome     │      │    idade    │      │   altura    │
│─────────────│      │─────────────│      │─────────────│
│   "Luiz"    │      │     24      │      │    1.80     │
└─────────────┘      └─────────────┘      └─────────────┘
```

### Regras para nomear variáveis
- ✅ Use nomes descritivos: `idade`, `nomeDoUsuario`, `totalDeVendas`
- ✅ Comece com letra ou `_`
- ❌ Não comece com número: `1nome` é inválido
- ❌ Não use espaços: `minha idade` é inválido (use `minhaIdade` ou `minha_idade`)
- ❌ Não use acentos (boa prática geral)

### Em pseudocódigo
```
nome    ← "Luiz"
idade   ← 24
altura  ← 1.80
ativo   ← verdadeiro
```

### Em Python
```python
nome    = "Luiz"
idade   = 24
altura  = 1.80
ativo   = True
```

---

## 3. Tipos de Dados

Todo valor tem um **tipo**. O tipo diz ao computador como interpretar aquele dado.

| Tipo     | Nome técnico     | O que guarda            | Exemplos                   |
|----------|------------------|-------------------------|----------------------------|
| Inteiro  | `int`            | Números sem vírgula     | `0`, `42`, `-7`, `1000`    |
| Real     | `float`          | Números com vírgula     | `3.14`, `-0.5`, `1.75`     |
| Texto    | `string` / `str` | Sequência de caracteres | `"Luiz"`, `"abc"`, `"123"` |
| Booleano | `bool`           | Verdadeiro ou Falso     | `True` / `False`           |

> ⚠️ **Atenção:** `"123"` (string) é diferente de `123` (int)!
> Um é texto, o outro é número. Você não pode somar texto com número.

```python
# Isso funciona:
total = 10 + 5          # 15

# Isso dá erro:
total = "10" + 5        # TypeError!

# Precisa converter:
total = int("10") + 5   # 15 ✅
```

---

## 4. Operadores Aritméticos

São os operadores para fazer cálculos matemáticos.

| Operador | Operação         | Exemplo   | Resultado |
|----------|------------------|-----------|-----------|
| `+`      | Soma             | `10 + 3`  |    `13`   |
| `-`      | Subtração        | `10 - 3`  | `7`       |
| `*`      | Multiplicação    | `10 * 3`  | `30`      |
| `/`      | Divisão          | `10 / 3`  | `3.333...`|
| `//`     | Divisão inteira  | `10 // 3` | `3`       | 
| `%`      | Resto da divisão | `10 % 3`  | `1`       |
| `**`     | Potência         | `2 ** 8`  | `256`     |

### O operador `%` (módulo) — muito útil!
Ele retorna o **resto** de uma divisão.

# Para ficar mais claro, imagine assim: quando você divide 10 para 3 dará um numero quebrado como 3,33...., a divisição inteira ira arredondar o numero para não ficar com essas casas decimais sobrando: 10 // 3 : 9, para saber oque sobra vc pode usar o %, ele ira falar que sobra 1
```
10 ÷ 3 = 3  com resto  1   →   10 % 3 = 1
20 ÷ 4 = 5  com resto  0   →   20 % 4 = 0  (divisível!)
 7 ÷ 2 = 3  com resto  1   →    7 % 2 = 1  (ímpar!)
```

> 💡 **Truque:** se `numero % 2 == 0`, o número é **par**!

### Precedência (ordem das operações)
O computador segue a mesma ordem da matemática:
1. `**` (potência)
2. `*`, `/`, `//`, `%`
3. `+`, `-`

```python
resultado = 2 + 3 * 4      # 14 (não 20!)
resultado = (2 + 3) * 4    # 20 (parênteses primeiro)
```

---

## 5. Operadores de Comparação

Comparam dois valores e sempre retornam **Verdadeiro** ou **Falso**.

| Operador | Significado    | Exemplo  | Resultado |
|----------|----------------|----------|-----------|
| `==`     | Igual a        | `5 == 5` | `True`    |
| `!=`     | Diferente de   | `5 != 3` | `True`    |
| `>`      | Maior que      | `5 > 3`  | `True`    |
| `<`      | Menor que      | `5 < 3`  | `False`   |
| `>=`     | Maior ou igual | `5 >= 5` | `True`    |
| `<=`     | Menor ou igual | `3 <= 5` | `True`    |

> ⚠️ Não confunda `=` (atribuição) com `==` (comparação)!
> `x = 5` → guarda 5 em x
> `x == 5` → pergunta: "x é igual a 5?"

---

## 6. Operadores Lógicos

Combinam duas ou mais condições.

### AND (E) — ambas precisam ser verdadeiras
```
Verdadeiro E Verdadeiro = Verdadeiro
Verdadeiro E Falso      = Falso
Falso      E Verdadeiro = Falso
Falso      E Falso      = Falso
```

### OR (OU) — basta uma ser verdadeira
```
Verdadeiro OU Verdadeiro = Verdadeiro
Verdadeiro OU Falso      = Verdadeiro
Falso      OU Verdadeiro = Verdadeiro
Falso      OU Falso      = Falso
```

### NOT (NÃO) — inverte o valor
```
NÃO Verdadeiro = Falso
NÃO Falso      = Verdadeiro
```

### Exemplo prático
```python
idade = 24
tem_carteira = True

# Pode dirigir se tiver 18+ E tiver carteira
pode_dirigir = (idade >= 18) and tem_carteira   # True

# Desconto se for menor de 12 OU maior de 60
tem_desconto = (idade < 12) or (idade > 60)     # False
```

---

## 7. Entrada e Saída de Dados

### Saída — mostrar informação para o usuário
```python
print("Olá, mundo!")
print(42)
print(3.14)

# Misturando texto e variáveis (f-string — mais moderno)
nome = "Luiz"
idade = 24
print(f"Meu nome é {nome} e tenho {idade} anos.")
# → Meu nome é Luiz e tenho 24 anos.
```

### Entrada — ler informação do usuário
```python
# input() sempre retorna texto (string)!
nome = input("Digite seu nome: ")

# Para ler números, precisa converter:
idade  = int(input("Digite sua idade: "))    # inteiro
altura = float(input("Digite sua altura: ")) # decimal
```

> 💡 **Lembre-se:** `input()` SEMPRE retorna string. Se o usuário digitar `25`,
> o Python recebe `"25"` (texto), não `25` (número). Por isso use `int()` ou `float()`.

---

## 8. Estrutura Condicional (SE / SENÃO)

Permite que o programa **tome decisões** com base em condições.

### Fluxo visual
```
         [início]
             │
         [condição]
          /       \
      SIM           NÃO
       │               │
  [bloco A]       [bloco B]
       │               │
         \           /
          [continua]
```

### Sintaxe
```python
if condição:
    # executa se condição for verdadeira
elif outra_condição:
    # executa se a segunda condição for verdadeira
else:
    # executa se nenhuma condição for verdadeira
```

### Exemplo completo
```python
nota = float(input("Digite sua nota (0-10): "))

if nota >= 7:
    print("✅ Aprovado!")
elif nota >= 5:
    print("⚠️ Recuperação")
else:
    print("❌ Reprovado")
```

### Exemplo com operadores lógicos
```python
hora = int(input("Que hora são? "))

if hora >= 6 and hora < 12:
    print("Bom dia!")
elif hora >= 12 and hora < 18:
    print("Boa tarde!")
else:
    print("Boa noite!")
```

---

## 9. Loop ENQUANTO (while)

Repete um bloco de código **enquanto** uma condição for verdadeira.

```python
# Estrutura:
while condição:
    # código que repete
```

### Exemplo — contador
```python
contador = 1

while contador <= 5:
    print(f"Contagem: {contador}")
    contador += 1    # ESSENCIAL! Sem isso, loop infinito!

# Saída:
# Contagem: 1
# Contagem: 2
# Contagem: 3
# Contagem: 4
# Contagem: 5
```

> ⚠️ **PERIGO — Loop infinito!** Se a condição nunca se tornar falsa, o programa
> trava. Sempre garanta que algo dentro do loop vai eventualmente fazer a condição
> ser falsa.

### Exemplo — validação de entrada
```python
# Fica pedindo até o usuário digitar um número válido
numero = int(input("Digite um número positivo: "))

while numero <= 0:
    print("Número inválido! Tente novamente.")
    numero = int(input("Digite um número positivo: "))

print(f"Ótimo! Você digitou {numero}.")
```

---

## 10. Loop PARA (for)

Ideal quando você sabe **quantas vezes** quer repetir.

```python
# Repete para cada item em uma sequência
for variável in sequência:
    # código que repete
```

### A função `range()`
Gera uma sequência de números.

```python
range(5)        # 0, 1, 2, 3, 4
range(1, 6)     # 1, 2, 3, 4, 5
range(0, 10, 2) # 0, 2, 4, 6, 8  (de 2 em 2)
range(10, 0, -1)# 10, 9, 8, ..., 1  (contagem regressiva)
```

### Exemplos
```python
# Contar de 1 a 10
for i in range(1, 11):
    print(i)

# Tabuada do 7
for i in range(1, 11):
    print(f"7 x {i} = {7 * i}")

# Percorrer uma lista
frutas = ["maçã", "banana", "laranja"]
for fruta in frutas:
    print(fruta)
```

---

## 11. Funções

Uma função é um **bloco de código com nome** que pode ser chamado várias vezes.
Pense nela como uma "mini-máquina": você coloca algo, ela processa e te devolve algo.

```python
# Definindo uma função
def nome_da_funcao(parâmetros):
    # código
    return resultado   # (opcional)

# Chamando a função
resultado = nome_da_funcao(argumentos)
```

### Por que usar funções?
- **Reutilização:** escreva uma vez, use quantas quiser
- **Organização:** divide o problema em partes menores
- **Legibilidade:** código mais fácil de entender

### Exemplos

```python
# Sem parâmetro, sem retorno
def saudacao():
    print("Olá! Bem-vindo!")

saudacao()   # chama a função
saudacao()   # pode chamar de novo!

# Com parâmetros
def saudar_pessoa(nome):
    print(f"Olá, {nome}! Bem-vindo!")

saudar_pessoa("Luiz")
saudar_pessoa("Maria")

# Com parâmetros e retorno
def somar(a, b):
    resultado = a + b
    return resultado

total = somar(10, 5)
print(total)   # 15

# Pode usar direto na expressão:
print(somar(3, 7))   # 10
```

### ⚠️ `return` encerra a função!
```python
def verificar(numero):
    if numero > 0:
        return "positivo"   # sai da função aqui
    elif numero < 0:
        return "negativo"   # ou aqui
    else:
        return "zero"       # ou aqui

print(verificar(10))   # positivo
print(verificar(-3))   # negativo
print(verificar(0))    # zero
```

---

## 📋 Resumo do Nível Básico

| Conceito | O que é | Exemplo rápido |
|----------|---------|----------------|
| Algoritmo | Sequência de passos | Receita de bolo |
| Variável | Caixinha de dados | `nome = "Luiz"` |
| Tipos | Categoria do dado | int, float, str, bool |
| Operadores arit. | Cálculos | `+`, `-`, `*`, `/`, `%` |
| Comparação | Compara valores | `==`, `!=`, `>`, `<` |
| Lógicos | Combina condições | `and`, `or`, `not` |
| `print` / `input` | Saída / Entrada | Comunicação com usuário |
| `if/elif/else` | Decisão | Executa código condicionalmente |
| `while` | Loop condicional | Repete enquanto algo for verdadeiro |
| `for` | Loop contável | Repete N vezes |
| Função | Bloco reutilizável | `def somar(a, b):` |

---

> ✅ Conteúdo lido? Agora abra `exercicios.md` e resolva todos os exercícios!
> **Não avance para o nível intermediário sem terminar os exercícios.**
