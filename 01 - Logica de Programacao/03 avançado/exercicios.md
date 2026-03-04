# 🔴 Exercícios — Nível Avançado

> **Regras:**
> - Crie um arquivo `.py` para cada exercício: `ex01.py`, `ex02.py`...
> - Estes exercícios exigem **raciocínio lógico mais aprofundado** — é normal travar
> - Se ficou 1h sem progresso, releia a seção correspondente no `conteudo.md`
> - **Não use `sort()` ou `sorted()` nos exercícios de ordenação** — implemente você mesmo

---

## ✅ Meu progresso

- [ ] Exercício 01
- [ ] Exercício 02
- [ ] Exercício 03
- [ ] Exercício 04
- [ ] Exercício 05
- [ ] Exercício 06
- [ ] Exercício 07
- [ ] Exercício 08
- [ ] Exercício 09
- [ ] Exercício 10
- [ ] 🏆 Desafio

---

## Exercício 01 — Fatorial Recursivo

**Tema:** Recursão, caso base, caso recursivo

Implemente uma função `fatorial(n)` que calcula o fatorial de um número usando **recursão** (sem usar loops `for` ou `while`).

Requisitos:
1. A função deve ter exatamente **um caso base** e **um caso recursivo**
2. Tratar o caso de `n = 0` (fatorial de 0 é 1)
3. Tratar entrada inválida: se `n` for negativo, retornar `None` e exibir uma mensagem de erro
4. Após implementar, teste com os valores: 0, 1, 5, 10, 12
5. **Bônus:** implemente também a versão **iterativa** (com loop) e compare os resultados

**Saída esperada:**
```
fatorial(0)  = 1
fatorial(1)  = 1
fatorial(5)  = 120
fatorial(10) = 3628800
fatorial(12) = 479001600
```

---

## Exercício 02 — Fibonacci Recursivo e Iterativo

**Tema:** Recursão, loops, comparação de desempenho

Implemente a sequência de Fibonacci de **duas formas diferentes**:
1. `fibonacci_recursivo(n)` — usando recursão
2. `fibonacci_iterativo(n)` — usando um loop

Depois:
- Exiba os primeiros 15 números da sequência usando cada versão
- Use o módulo `time` para medir o tempo de execução de cada versão para `n = 35`
- Compare e explique (em um comentário no código) por que uma é mais rápida que a outra

> 💡 Para medir tempo: `import time` → `inicio = time.time()` → seu código → `fim = time.time()` → `print(fim - inicio)`

---

## Exercício 03 — Soma Recursiva de Lista

**Tema:** Recursão com listas, fatiamento

Implemente a função `soma_lista(lista)` que soma todos os elementos de uma lista usando **apenas recursão** (sem `sum()`, sem loops).

**Dica para pensar recursivamente:**
- A soma de uma lista vazia é 0 (caso base)
- A soma de uma lista não-vazia é: `primeiro elemento + soma do resto da lista`

Teste com:
- `[]` → 0
- `[5]` → 5
- `[1, 2, 3, 4, 5]` → 15
- `[10, -3, 7, 2]` → 16

**Bônus:** implemente também `maximo_lista(lista)` que encontra o maior elemento recursivamente.

---

## Exercício 04 — Busca Binária do Zero

**Tema:** Busca binária, lógica iterativa, contagem de passos

Implemente a função `busca_binaria(lista, alvo)` do zero (sem usar bibliotecas).

Requisitos:
1. A lista de entrada **já deve estar ordenada** (verifique isso no início da função)
2. A função deve retornar o **índice** do elemento, ou `-1` se não encontrar
3. A função deve também retornar **quantas comparações** foram feitas
4. Teste com uma lista de 100 elementos ordenados e compare com a busca linear: em quantas comparações cada uma encontra o elemento no pior caso?

**Formato de retorno:** `(índice, comparações)`

---

## Exercício 05 — Bubble Sort com Visualização

**Tema:** Bubble Sort, loops aninhados, impressão de estado

Implemente o **Bubble Sort** e adicione uma funcionalidade de visualização que mostra a lista **após cada troca**, com o par sendo comparado destacado.

Exemplo de saída:
```
Lista inicial: [5, 3, 1, 4, 2]

Passagem 1:
  Comparando 5 e 3 → trocou:  [3, 5, 1, 4, 2]
  Comparando 5 e 1 → trocou:  [3, 1, 5, 4, 2]
  Comparando 5 e 4 → trocou:  [3, 1, 4, 5, 2]
  Comparando 5 e 2 → trocou:  [3, 1, 4, 2, 5]
...

Lista final: [1, 2, 3, 4, 5]
Total de trocas realizadas: X
```

**Bônus:** adicione uma versão otimizada do Bubble Sort que para cedo se nenhuma troca ocorreu em uma passagem completa.

---

## Exercício 06 — Selection Sort e Comparação

**Tema:** Selection Sort, comparação de algoritmos

1. Implemente o **Selection Sort** do zero
2. Gere uma lista de **500 números aleatórios** (use `random.sample(range(1000), 500)`)
3. Ordene a **mesma lista** usando Bubble Sort, Selection Sort e o `sorted()` nativo do Python
4. Meça o tempo de execução de cada um com `time.time()`
5. Exiba uma tabela comparando: nome do algoritmo, tempo de execução, número de trocas/comparações realizadas

> 💡 Para contar comparações, adicione um contador incrementado a cada `if` de comparação.

---

## Exercício 07 — Map, Filter e Reduce na Prática

**Tema:** Funções de ordem superior, lambda, list comprehension

Dada a lista abaixo (não a altere):
```python
produtos = [
    {"nome": "Notebook",  "preco": 3500.00, "categoria": "eletronicos"},
    {"nome": "Mouse",     "preco":   89.90, "categoria": "eletronicos"},
    {"nome": "Cadeira",   "preco":  799.00, "categoria": "moveis"},
    {"nome": "Mesa",      "preco":  450.00, "categoria": "moveis"},
    {"nome": "Teclado",   "preco":  150.00, "categoria": "eletronicos"},
    {"nome": "Lampada",   "preco":   25.00, "categoria": "casa"},
    {"nome": "Monitor",   "preco": 1200.00, "categoria": "eletronicos"},
]
```

Usando **map**, **filter** e **reduce** (ou list comprehensions), resolva:

1. Liste apenas os produtos da categoria `"eletronicos"`
2. Liste os nomes de todos os produtos com preço acima de R$ 200
3. Aplique um desconto de 10% em todos os eletrônicos e exiba os novos preços
4. Calcule o valor total de todos os produtos juntos
5. Encontre o produto mais caro
6. Ordene os produtos por preço (do menor para o maior) sem usar `sort()` diretamente — use `sorted()` com `key`

---

## Exercício 08 — Fibonacci com Memoização

**Tema:** Memoização, dicionários, recursão otimizada

1. Implemente `fibonacci_memo(n, memo={})` com memoização manual usando um dicionário
2. Implemente `fibonacci_cache(n)` usando o decorador `@cache` do módulo `functools`
3. Compare o desempenho das 3 versões (recursiva simples, memo manual, @cache) para `n = 35`
4. Imprima uma tabela mostrando o número de vezes que cada versão **chamou a função recursivamente** (adicione um contador global para isso)

**Tabela esperada:**
```
| Versão            | n=35 | Tempo (s) | Chamadas recursivas |
|-------------------|------|-----------|---------------------|
| Recursiva simples |  9   | 0.xxxxx   | 29.860.703          |
| Com memo manual   |  9   | 0.00001   | 67                  |
| Com @cache        |  9   | 0.00001   | 67                  |
```

---

## Exercício 09 — Busca e Ordenação Combinadas

**Tema:** Todos os algoritmos juntos, tomada de decisão

Crie um sistema de **biblioteca de livros** que:

1. Tem uma lista de pelo menos **20 livros** (dicionários com `titulo`, `autor`, `ano`)
2. Implementa as seguintes buscas **do zero**:
   - `buscar_por_titulo(livros, titulo)` → busca linear (case-insensitive)
   - `buscar_por_ano(livros, ano)` → busca binária (a lista deve estar ordenada por ano)
3. Implementa a ordenação **do zero**:
   - `ordenar_por_titulo(livros)` → usando Selection Sort
   - `ordenar_por_ano(livros)` → usando Bubble Sort
4. Exibe um menu interativo para o usuário

**Ponto de reflexão (escreva como comentário no código):** para uma biblioteca com 10 milhões de livros, qual busca seria mais eficiente? Por quê?

---

## Exercício 10 — Merge Sort do Zero

**Tema:** Merge Sort, recursão, dividir e conquistar

Implemente o **Merge Sort** completamente do zero, com as duas funções:
- `merge_sort(lista)` — divide a lista recursivamente
- `mesclar(esquerda, direita)` — junta duas listas ordenadas

Requisitos:
1. **Não use** `sort()`, `sorted()`, ou qualquer função pronta de ordenação
2. Adicione `print` para visualizar as divisões e mesclagens:
   ```
   Dividindo: [38, 27, 43, 3]
     Dividindo: [38, 27]
       Dividindo: [38]  → base
       Dividindo: [27]  → base
     Mesclando: [38] + [27] → [27, 38]
   ...
   ```
3. Conte o número total de **comparações** feitas durante a mesclagem
4. Compare este número com o número de comparações do Bubble Sort para a mesma lista

---

## 🏆 Desafio — Sistema de Ranking com Algoritmos Reais

**Tema:** Tudo do nível avançado integrado

Crie um sistema completo de **ranking de jogadores** para um jogo fictício.

**Estrutura dos dados:**
```python
# Cada jogador tem:
jogador = {
    "id": 1,
    "nome": "Luiz",
    "pontuacao": 4750,
    "nivel": 15,
    "vitorias": 42,
    "derrotas": 18
}
```

**Funcionalidades obrigatórias:**

1. **Busca** por nome usando **busca binária** (após ordenar por nome) — retorna o jogador e sua posição no ranking
2. **Ranking por pontuação** usando **Merge Sort** (do maior para o menor)
3. **Ranking por nível** usando **Selection Sort**
4. **Estatísticas recursivas:**
   - `taxa_vitoria_media(jogadores)` — calcula recursivamente a média de vitórias/(vitórias+derrotas)
   - `maior_pontuacao(jogadores)` — encontra recursivamente o jogador com mais pontos
5. **Filtros funcionais** (use map/filter/reduce):
   - Jogadores com taxa de vitória acima de 60%
   - Total de pontos de todos os jogadores somados
   - Nomes de todos os jogadores com nível ≥ 10

**Bônus difícil:** implemente uma função `recomendar_adversario(jogador, todos_jogadores)` que usa **busca binária** (após ordenar por pontuação) para encontrar o jogador com a pontuação mais próxima à do jogador informado — para criar uma partida equilibrada.

---

> 🎉 **PARABÉNS!** Se chegou até aqui, você domina a lógica de programação.
> Agora você está pronto para mergulhar em qualquer linguagem de programação
> com uma base sólida de raciocínio computacional.
>
> **Próximo passo:** `../../02 - HTML e CSS/` ou `../../03 - Python/`
