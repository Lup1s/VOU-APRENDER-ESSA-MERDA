# 🔴 Nível Avançado — Lógica de Programação

> Pré-requisito: ter concluído **todos** os exercícios do nível intermediário.
> Aqui você vai entender como os programas realmente funcionam por dentro.

---

## 1. Recursão

**Recursão** é quando uma função **chama a si mesma** para resolver um problema.
A ideia é quebrar um problema grande em um problema **menor e igual**.

### A regra de ouro da recursão
Toda função recursiva precisa de **dois elementos obrigatórios:**

1. **Caso base** → a condição que para a recursão (sem isso, loop infinito!)
2. **Caso recursivo** → chama a função com um input menor

```
Problema Grande
    └── Problema Menor
            └── Problema Ainda Menor
                    └── ...
                            └── Caso Base (para aqui!)
```

### Exemplo clássico — Fatorial

Fatorial de N = N × (N-1) × (N-2) × ... × 1
- Fatorial de 5 = 5 × 4 × 3 × 2 × 1 = 120

**Raciocínio recursivo:**
- fatorial(5) = 5 × fatorial(4)
- fatorial(4) = 4 × fatorial(3)
- fatorial(3) = 3 × fatorial(2)
- fatorial(2) = 2 × fatorial(1)
- fatorial(1) = 1  ← **caso base!**

```python
def fatorial(n):
    # Caso base — para a recursão
    if n == 1 or n == 0:
        return 1

    # Caso recursivo — chama com n menor
    return n * fatorial(n - 1)

print(fatorial(5))   # 120
print(fatorial(0))   # 1
```

### Visualizando a pilha de chamadas

```
fatorial(5)
  └─ 5 * fatorial(4)
           └─ 4 * fatorial(3)
                    └─ 3 * fatorial(2)
                             └─ 2 * fatorial(1)
                                      └─ 1  ← retorna 1
                             └─ retorna 2 * 1 = 2
                    └─ retorna 3 * 2 = 6
           └─ retorna 4 * 6 = 24
  └─ retorna 5 * 24 = 120
```

### Exemplo — Fibonacci

Sequência: 0, 1, 1, 2, 3, 5, 8, 13, 21, ...
Regra: fib(n) = fib(n-1) + fib(n-2)

```python
def fibonacci(n):
    if n <= 1:          # casos base: fib(0) = 0, fib(1) = 1
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

for i in range(10):
    print(fibonacci(i), end=" ")
# 0 1 1 2 3 5 8 13 21 34
```

> ⚠️ Este fibonacci recursivo é **lento** para números grandes (recalcula
> muita coisa). É um ótimo exemplo didático, mas na prática usa-se memoização
> ou a versão iterativa (com loop).

---

## 2. Complexidade de Algoritmos (Big O — intuição)

**Complexidade** mede como o tempo de execução de um algoritmo **cresce** conforme
o tamanho do input aumenta. A notação usada é **O(...)**.

### Os casos mais comuns

| Notação | Nome | Descrição | Exemplo |
|---------|------|-----------|---------|
| O(1) | Constante | Tempo fixo, independente do tamanho | Acessar `lista[5]` |
| O(log n) | Logarítmica | Dobrar o input → só +1 passo | Busca binária |
| O(n) | Linear | Dobrar o input → dobra o tempo | Percorrer lista |
| O(n log n) | Linearítmica | Muito eficiente para ordenação | Merge Sort |
| O(n²) | Quadrática | Dobrar o input → 4× mais lento | Bubble Sort |
| O(2ⁿ) | Exponencial | Muito lento para inputs grandes | Fibonacci recursivo |

### Visualizando:
```
n = 10:
  O(1)     →         1 operação
  O(log n) →         4 operações
  O(n)     →        10 operações
  O(n²)    →       100 operações
  O(2ⁿ)   →     1.024 operações

n = 1.000:
  O(1)     →             1 operação
  O(log n) →            10 operações
  O(n)     →         1.000 operações
  O(n²)    →     1.000.000 operações
  O(2ⁿ)   →  infinitamente lento 💀
```

> 💡 Você não precisa calcular a complexidade exata agora. O importante é ter
> a **intuição**: loops simples são O(n), loops aninhados são O(n²),
> dividir o problema pela metade a cada passo é O(log n).

---

## 3. Busca Linear

A forma mais simples de procurar um elemento em uma lista: **percorra do início
ao fim** até encontrar.

```python
def busca_linear(lista, alvo):
    for i in range(len(lista)):
        if lista[i] == alvo:
            return i       # retorna o índice onde encontrou
    return -1              # -1 significa "não encontrou"

numeros = [5, 3, 8, 1, 9, 2, 7]
print(busca_linear(numeros, 9))    # 4 (está no índice 4)
print(busca_linear(numeros, 10))   # -1 (não está na lista)
```

**Complexidade:** O(n) — no pior caso, percorre a lista inteira.

**Quando usar:** quando a lista é pequena ou está desordenada.

---

## 4. Busca Binária

Muito mais eficiente que a busca linear, mas **a lista precisa estar ordenada**.

**Ideia:** em vez de percorrer do início, divide a lista na metade a cada passo.
Funciona como procurar uma palavra no dicionário — você abre no meio, vê se
a palavra vem antes ou depois, e descarta metade.

```python
def busca_binaria(lista, alvo):
    esquerda = 0
    direita = len(lista) - 1

    while esquerda <= direita:
        meio = (esquerda + direita) // 2   # índice do meio

        if lista[meio] == alvo:
            return meio            # encontrou!
        elif lista[meio] < alvo:
            esquerda = meio + 1    # alvo está na metade direita
        else:
            direita = meio - 1     # alvo está na metade esquerda

    return -1   # não encontrou

numeros = [1, 3, 5, 7, 9, 11, 13, 15]   # PRECISA estar ordenada!
print(busca_binaria(numeros, 7))    # 3
print(busca_binaria(numeros, 6))    # -1
```

**Complexidade:** O(log n) — para 1 bilhão de elementos, faz no máximo 30 comparações!

---

## 5. Bubble Sort (Ordenação por Bolha)

Um dos algoritmos de ordenação mais simples. A ideia é **comparar pares adjacentes**
e trocar se estiverem na ordem errada. Os maiores valores "sobem" para o final
como bolhas.

```python
def bubble_sort(lista):
    n = len(lista)
    for i in range(n):
        # A cada passagem, o maior elemento vai para o final
        for j in range(0, n - i - 1):
            if lista[j] > lista[j + 1]:
                # Troca os dois elementos
                lista[j], lista[j + 1] = lista[j + 1], lista[j]
    return lista

numeros = [64, 34, 25, 12, 22, 11, 90]
print(bubble_sort(numeros))
# [11, 12, 22, 25, 34, 64, 90]
```

**Visualizando uma passagem com `[5, 3, 1, 4]`:**
```
[5, 3, 1, 4] → compara 5 e 3 → troca → [3, 5, 1, 4]
[3, 5, 1, 4] → compara 5 e 1 → troca → [3, 1, 5, 4]
[3, 1, 5, 4] → compara 5 e 4 → troca → [3, 1, 4, 5] ← 5 chegou ao fim!
```

**Complexidade:** O(n²) — lento para listas grandes, mas didático para aprender.

---

## 6. Selection Sort (Ordenação por Seleção)

Outra abordagem: a cada passagem, **encontra o menor elemento** e o coloca
na posição correta.

```python
def selection_sort(lista):
    n = len(lista)
    for i in range(n):
        # Encontra o índice do menor elemento no restante da lista
        indice_minimo = i
        for j in range(i + 1, n):
            if lista[j] < lista[indice_minimo]:
                indice_minimo = j

        # Troca o menor com o elemento na posição i
        lista[i], lista[indice_minimo] = lista[indice_minimo], lista[i]

    return lista
```

**Complexidade:** O(n²) — similar ao Bubble Sort.

---

## 7. Merge Sort (Ordenação por Mesclagem)

Um algoritmo muito mais eficiente que usa **recursão** e a estratégia de
**dividir para conquistar**.

**Ideia:**
1. Divide a lista na metade
2. Ordena cada metade recursivamente
3. Mescla as duas metades ordenadas

```python
def merge_sort(lista):
    if len(lista) <= 1:
        return lista   # caso base: lista de 0 ou 1 elemento já está ordenada

    # Divide na metade
    meio = len(lista) // 2
    esquerda = merge_sort(lista[:meio])    # ordena metade esquerda
    direita  = merge_sort(lista[meio:])    # ordena metade direita

    return mesclar(esquerda, direita)

def mesclar(esq, dir):
    resultado = []
    i = j = 0

    while i < len(esq) and j < len(dir):
        if esq[i] <= dir[j]:
            resultado.append(esq[i])
            i += 1
        else:
            resultado.append(dir[j])
            j += 1

    # Adiciona os elementos restantes
    resultado.extend(esq[i:])
    resultado.extend(dir[j:])
    return resultado

print(merge_sort([38, 27, 43, 3, 9, 82, 10]))
# [3, 9, 10, 27, 38, 43, 82]
```

**Complexidade:** O(n log n) — muito mais eficiente que Bubble/Selection Sort!

---

## 8. Funções de Ordem Superior

Em Python, funções são "cidadãos de primeira classe" — você pode passá-las como
argumento para outras funções!

### `map()` — aplica uma função a cada elemento
```python
numeros = [1, 2, 3, 4, 5]

# Sem map:
dobros = []
for n in numeros:
    dobros.append(n * 2)

# Com map:
dobros = list(map(lambda n: n * 2, numeros))
# [2, 4, 6, 8, 10]
```

### `filter()` — filtra elementos com base em uma condição
```python
numeros = [1, 2, 3, 4, 5, 6, 7, 8]

pares = list(filter(lambda n: n % 2 == 0, numeros))
# [2, 4, 6, 8]
```

### `reduce()` — reduz a lista a um único valor
```python
from functools import reduce

numeros = [1, 2, 3, 4, 5]
soma = reduce(lambda acc, n: acc + n, numeros)
# 15  (equivale a: ((((1+2)+3)+4)+5))
```

### List Comprehension (forma pythônica preferida)
```python
# Equivalente ao map:
dobros = [n * 2 for n in numeros]

# Equivalente ao filter:
pares = [n for n in numeros if n % 2 == 0]

# Combinado (filter + map):
dobros_pares = [n * 2 for n in numeros if n % 2 == 0]
```

---

## 9. Memoização

Técnica para **guardar resultados já calculados** e não recalcular.
Transforma o Fibonacci O(2ⁿ) em O(n)!

```python
# Sem memoização — recalcula o mesmo valor muitas vezes
def fib_lento(n):
    if n <= 1:
        return n
    return fib_lento(n-1) + fib_lento(n-2)

# Com memoização — guarda resultados em um dicionário
def fib_rapido(n, memo={}):
    if n in memo:
        return memo[n]   # já calculou! pega do cache
    if n <= 1:
        return n
    memo[n] = fib_rapido(n-1, memo) + fib_rapido(n-2, memo)
    return memo[n]

# Com o decorador @cache do Python (mais elegante)
from functools import cache

@cache
def fib(n):
    if n <= 1:
        return n
    return fib(n-1) + fib(n-2)

print(fib(50))   # resposta imediata!
```

---

## 📋 Resumo do Nível Avançado

| Conceito | O que é |
|----------|---------|
| Recursão | Função que chama a si mesma |
| Caso base | Condição que para a recursão |
| Big O | Notação para complexidade de algoritmos |
| Busca linear | Percorre do início ao fim — O(n) |
| Busca binária | Divide pela metade — O(log n) — lista ordenada |
| Bubble Sort | Compara pares adjacentes — O(n²) |
| Selection Sort | Seleciona o mínimo — O(n²) |
| Merge Sort | Divide e conquista — O(n log n) |
| map/filter/reduce | Funções de ordem superior |
| Memoização | Cache de resultados já calculados |

---

> ✅ Conteúdo lido? Agora abra `exercicios.md` e resolva todos os exercícios!
> **Você estará no nível de quem já pensa como um programador de verdade.**
