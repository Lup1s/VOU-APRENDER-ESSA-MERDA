# 🟡 Nível Intermediário — Lógica de Programação

> Pré-requisito: ter concluído **todos** os exercícios do nível básico.
> Aqui as coisas ficam mais interessantes — e mais poderosas!

---

## 1. Condicionais Aninhadas

Você pode colocar um `if` **dentro de outro** `if`. Isso se chama condicional aninhada.

```python
nota = 8.5
frequencia = 75  # porcentagem

if frequencia >= 75:
    # só verifica a nota se a frequência for OK
    if nota >= 7:
        print("Aprovado por nota e frequência!")
    else:
        print("Frequência OK, mas nota insuficiente.")
else:
    print("Reprovado por frequência (abaixo de 75%).")
```

### Quando usar?
Use quando uma condição só faz sentido **se outra condição já for verdadeira**.

> ⚠️ Cuidado com excesso de aninhamento. Se você tiver `if` dentro de `if` dentro
> de `if`, o código fica difícil de ler. Prefira usar `and` / `or` quando possível.

---

## 2. Operador Ternário

Uma forma compacta de escrever um `if/else` simples em **uma linha só**.

```python
# Forma normal:
if idade >= 18:
    status = "maior de idade"
else:
    status = "menor de idade"

# Forma ternária (equivalente):
status = "maior de idade" if idade >= 18 else "menor de idade"

# Uso direto no print:
print("Par" if numero % 2 == 0 else "Ímpar")
```

> 💡 Use o ternário apenas em casos simples. Para lógica complexa, o `if/else` normal é mais legível.

---

## 3. match/case (Python 3.10+)

Similar ao `switch/case` de outras linguagens. Útil quando você testa o mesmo
valor contra várias possibilidades.

```python
dia = int(input("Digite um número (1-7): "))

match dia:
    case 1:
        print("Segunda-feira")
    case 2:
        print("Terça-feira")
    case 3:
        print("Quarta-feira")
    case 4:
        print("Quinta-feira")
    case 5:
        print("Sexta-feira")
    case 6:
        print("Sábado")
    case 7:
        print("Domingo")
    case _:           # "_" é o caso padrão (equivalente ao else)
        print("Número inválido")
```

---

## 4. Loops Aninhados

Um loop **dentro de outro loop**. O loop interno executa **por completo** para cada
iteração do loop externo.

```python
# Visualizando a execução:
for i in range(1, 4):         # i = 1, 2, 3
    for j in range(1, 4):     # j = 1, 2, 3 (para CADA valor de i)
        print(f"i={i}, j={j}")

# Saída:
# i=1, j=1  |  i=1, j=2  |  i=1, j=3
# i=2, j=1  |  i=2, j=2  |  i=2, j=3
# i=3, j=1  |  i=3, j=2  |  i=3, j=3
```

### Exemplo clássico — Tabela de multiplicação
```python
for i in range(1, 11):
    for j in range(1, 11):
        print(f"{i*j:4}", end="")   # :4 = ocupa 4 espaços (alinhamento)
    print()   # quebra de linha no fim de cada linha
```

### Exemplo — Padrão de estrelas
```python
# Triângulo
for i in range(1, 6):
    print("*" * i)

# Saída:
# *
# **
# ***
# ****
# *****
```

---

## 5. break e continue

Controlam o fluxo dentro de loops.

### `break` — interrompe o loop imediatamente
```python
for i in range(1, 11):
    if i == 5:
        break      # para tudo quando i chegar em 5
    print(i)

# Saída: 1 2 3 4
```

### `continue` — pula para a próxima iteração
```python
for i in range(1, 11):
    if i % 2 == 0:
        continue   # pula os pares
    print(i)

# Saída: 1 3 5 7 9
```

### Exemplo prático com `break`
```python
# Menu que funciona até o usuário querer sair
while True:
    opcao = input("Digite algo ('sair' para encerrar): ")
    if opcao == "sair":
        break
    print(f"Você digitou: {opcao}")

print("Programa encerrado.")
```

---

## 6. Funções Avançadas

### Múltiplos parâmetros e valor padrão
```python
def apresentar(nome, idade, cidade="Brasil"):
    print(f"{nome}, {idade} anos, de {cidade}")

apresentar("Luiz", 20, "São Paulo")  # Luiz, 20 anos, de São Paulo
apresentar("Ana", 25)                 # Ana, 25 anos, de Brasil
```

### Retornando múltiplos valores
```python
def calcular_estatisticas(numeros):
    total = sum(numeros)
    media = total / len(numeros)
    maximo = max(numeros)
    minimo = min(numeros)
    return media, maximo, minimo   # retorna 3 valores de uma vez!

media, maior, menor = calcular_estatisticas([5, 10, 3, 8, 1])
print(f"Média: {media}, Maior: {maior}, Menor: {menor}")
```

### Funções que chamam outras funções
```python
def calcular_area(base, altura):
    return base * altura

def calcular_volume(base, altura, profundidade):
    area = calcular_area(base, altura)  # chamando outra função!
    return area * profundidade

print(calcular_volume(3, 4, 5))   # 60
```

---

## 7. Escopo de Variáveis

**Escopo** define onde uma variável existe e pode ser acessada.

### Variável local — existe apenas dentro da função
```python
def minha_funcao():
    x = 10          # variável LOCAL — só existe aqui dentro
    print(x)        # funciona

minha_funcao()
print(x)            # ❌ ERRO! x não existe fora da função
```

### Variável global — existe em todo o programa
```python
contador = 0        # variável GLOBAL

def incrementar():
    global contador         # diz ao Python: use a variável global
    contador += 1

incrementar()
incrementar()
print(contador)     # 2
```

> 💡 **Boa prática:** evite usar muitas variáveis globais. Prefira passar valores
> como **parâmetros** e receber resultados com **return**.

---

## 8. Listas (Arrays)

Uma lista armazena **múltiplos valores** em uma única variável, em ordem.

```python
notas = [7.5, 8.0, 6.5, 9.0, 5.5]
#         [0]  [1]  [2]  [3]  [4]   ← índices (começam em 0!)
```

### Acessando elementos
```python
print(notas[0])    # 7.5  (primeiro)
print(notas[-1])   # 5.5  (último — índice negativo!)
print(notas[1:3])  # [8.0, 6.5]  (fatiamento: índice 1 até 2)
```

### Modificando a lista
```python
notas.append(7.0)          # adiciona no FIM:     [7.5, 8.0, 6.5, 9.0, 5.5, 7.0]
notas.insert(0, 10.0)      # insere na posição 0: [10.0, 7.5, ...]
notas.remove(5.5)          # remove por VALOR
notas.pop(0)               # remove por ÍNDICE (e retorna o valor)
notas.sort()               # ordena em ordem crescente
notas.sort(reverse=True)   # ordena em ordem decrescente
notas.reverse()            # inverte a lista
```

### Informações da lista
```python
print(len(notas))       # quantidade de elementos
print(sum(notas))       # soma de todos os elementos
print(max(notas))       # maior valor
print(min(notas))       # menor valor
print(9.0 in notas)     # True — verifica se um valor está na lista
```

### Percorrendo listas
```python
# Percorrer os valores
for nota in notas:
    print(nota)

# Percorrer com índice
for i in range(len(notas)):
    print(f"Posição {i}: {notas[i]}")

# Percorrer com índice (forma pythônica)
for i, nota in enumerate(notas):
    print(f"Posição {i}: {nota}")
```

---

## 9. Manipulação de Strings

Strings são sequências de caracteres — e têm muitos métodos úteis!

### Acessando caracteres (igual a listas!)
```python
texto = "Python"
print(texto[0])      # P
print(texto[-1])     # n
print(texto[0:3])    # Pyt  (fatiamento)
print(len(texto))    # 6
```

### Métodos importantes
```python
frase = "  Olá, Mundo!  "

print(frase.upper())            # "  OLÁ, MUNDO!  "
print(frase.lower())            # "  olá, mundo!  "
print(frase.strip())            # "Olá, Mundo!"  (remove espaços das bordas)
print(frase.replace("Mundo", "Python"))   # "  Olá, Python!  "
print(frase.count("o"))         # conta ocorrências (case-sensitive)
print(frase.find("Mundo"))      # índice onde começa (-1 se não achar)
print(frase.startswith("  Olá")) # True
print(frase.endswith("!  "))    # True

palavras = frase.strip().split(", ")   # divide em lista: ["Olá", "Mundo!"]
print(", ".join(["a", "b", "c"]))      # "a, b, c" — une lista em string
```

### Verificações
```python
print("123".isdigit())     # True — só dígitos?
print("abc".isalpha())     # True — só letras?
print("  ".isspace())      # True — só espaços?
```

---

## 10. Listas de Listas (Matrizes)

Uma lista pode conter outras listas — formando uma **matriz** (tabela).

```python
# Matriz 3x3
matriz = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

print(matriz[0][0])   # 1  (linha 0, coluna 0)
print(matriz[1][2])   # 6  (linha 1, coluna 2)
print(matriz[2][1])   # 8  (linha 2, coluna 1)

# Percorrer a matriz inteira
for linha in matriz:
    for elemento in linha:
        print(elemento, end=" ")
    print()   # quebra de linha
```

---

## 📋 Resumo do Nível Intermediário

| Conceito | O que é |
|----------|---------|
| Condicionais aninhadas | `if` dentro de `if` |
| Operador ternário | `if/else` em uma linha |
| `match/case` | Comparação contra múltiplas opções |
| Loops aninhados | Loop dentro de loop |
| `break` / `continue` | Controle de fluxo em loops |
| Funções avançadas | Valor padrão, múltiplos retornos |
| Escopo | Onde a variável existe (local vs global) |
| Listas | Coleção ordenada de valores |
| Strings | Texto com métodos poderosos |
| Matrizes | Lista de listas |

---

> ✅ Conteúdo lido? Agora abra `exercicios.md` e resolva todos os exercícios!
