# 🟢 Exercícios — Nível Básico

> **Regras:**
> - Resolva **em ordem** — cada exercício prepara para o próximo
> - Use Python para implementar suas soluções
> - Crie um arquivo `.py` separado para cada exercício: `ex01.py`, `ex02.py`...
> - Não copie código da internet. Se travar, releia o `conteudo.md`
> - Só marque como concluído quando o código **rodar sem erros**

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

## Exercício 01 — Operações Básicas

**Tema:** Variáveis, `input()`, operadores aritméticos, `print()`

Crie um programa que:
1. Peça ao usuário que digite **dois números** (podem ser decimais)
2. Calcule e exiba na tela **todas as quatro operações** entre eles: soma, subtração, multiplicação e divisão
3. Exiba os resultados de forma organizada, com uma linha para cada operação

**Exemplo de saída esperada:**
```
Digite o primeiro número: 10
Digite o segundo número: 4

Soma:         14.0
Subtração:    6.0
Multiplicação: 40.0
Divisão:      2.5
```

> 💡 **Dica:** Use `float()` para converter a entrada e assim aceitar decimais também.

---

## Exercício 02 — Apresentação Personalizada

**Tema:** Variáveis, `input()`, `print()`, f-strings

Crie um programa que:
1. Peça o **nome** do usuário
2. Peça a **idade** do usuário
3. Peça a **cidade** onde o usuário mora
4. Exiba uma mensagem completa e bem formatada usando todas as informações
5. Calcule e informe em **quantos anos** o usuário terá 100 anos (dica: 100 - idade)

**Exemplo de saída esperada:**
```
Qual é o seu nome? Luiz
Qual é a sua idade? 20
Em qual cidade você mora? São Paulo

Olá, Luiz! Você tem 20 anos e mora em São Paulo.
Em 80 anos você terá 100 anos. Que incrível!
```

---

## Exercício 03 — Aprovação Escolar

**Tema:** Condicionais `if / elif / else`, operadores de comparação

Crie um programa que:
1. Peça ao usuário para digitar uma **nota** entre 0 e 10
2. Com base na nota, exiba a situação do aluno seguindo as regras abaixo:
   - Nota **maior ou igual a 7.0** → "Aprovado"
   - Nota **maior ou igual a 5.0 e menor que 7.0** → "Em recuperação"
   - Nota **menor que 5.0** → "Reprovado"
3. **Bônus:** verifique se a nota digitada é válida (entre 0 e 10). Se não for, exiba uma mensagem de erro.

**Exemplo de saída esperada:**
```
Digite sua nota: 6.5
Situação: Em recuperação
```

---

## Exercício 04 — Classificador de Número

**Tema:** Condicionais `if / elif / else`, operadores lógicos

Crie um programa que:
1. Peça ao usuário para digitar um **número inteiro**
2. Informe **duas coisas** sobre esse número:
   - Se é **positivo**, **negativo** ou **zero**
   - Se é **par** ou **ímpar** (se for zero, apenas informe que é zero)

**Exemplo de saída esperada:**
```
Digite um número inteiro: -7

O número -7 é negativo.
O número -7 é ímpar.
```

> 💡 **Dica:** Use o operador `%` para verificar se é par ou ímpar.

---

## Exercício 05 — Tabuada Completa

**Tema:** Loop `for`, `range()`, `input()`, formatação de saída

Crie um programa que:
1. Peça ao usuário para digitar um **número** (de 1 a 10)
2. Exiba a **tabuada completa** desse número, do 1 ao 10
3. Cada linha deve estar bem formatada e alinhada

**Exemplo de saída esperada:**
```
Digite um número para ver a tabuada: 7

--- Tabuada do 7 ---
7 x  1 =  7
7 x  2 = 14
7 x  3 = 21
...
7 x 10 = 70
```

---

## Exercício 06 — Contagem Progressiva e Regressiva

**Tema:** Loop `for`, `range()` com diferentes parâmetros

Crie um programa que:
1. Peça ao usuário dois números: **início** e **fim**
2. Exiba todos os números do início ao fim em ordem **crescente**
3. Em seguida, exiba os mesmos números em ordem **decrescente**
4. Por fim, exiba apenas os números **pares** nesse intervalo

**Exemplo de saída esperada:**
```
Número inicial: 1
Número final: 10

Crescente:   1 2 3 4 5 6 7 8 9 10
Decrescente: 10 9 8 7 6 5 4 3 2 1
Pares:       2 4 6 8 10
```

> 💡 **Dica:** Para imprimir na mesma linha, use `print(numero, end=" ")`.

---

## Exercício 07 — Soma Acumulada

**Tema:** Loop `while`, variável acumuladora, condição de parada

Crie um programa que:
1. Fique pedindo ao usuário para digitar números **repetidamente**
2. A cada número digitado, exiba a **soma acumulada** até o momento
3. Quando o usuário digitar **0 (zero)**, o programa deve parar e exibir o total final e quantos números foram somados

**Exemplo de saída esperada:**
```
Digite um número (0 para parar): 5
Soma atual: 5

Digite um número (0 para parar): 3
Soma atual: 8

Digite um número (0 para parar): 0

Você digitou 2 número(s).
Total final: 8
```

---

## Exercício 08 — Média da Turma

**Tema:** Loop `for`, `range()`, acumulador, condicionais

Crie um programa que:
1. Peça ao usuário **quantos alunos** tem na turma
2. Para cada aluno, leia o **nome** e a **nota** (0 a 10)
3. Ao final, exiba:
   - A **média** da turma
   - Quantos alunos foram **aprovados** (nota ≥ 7)
   - Quantos foram **reprovados** (nota < 7)
   - O nome do aluno com a **maior nota**

**Exemplo de saída esperada:**
```
Quantos alunos? 3
Nome do aluno 1: Ana   Nota: 8.0
Nome do aluno 2: João  Nota: 5.5
Nome do aluno 3: Maria Nota: 9.0

Média da turma: 7.5
Aprovados: 2  |  Reprovados: 1
Melhor nota: Maria com 9.0
```

---

## Exercício 09 — Funções Matemáticas

**Tema:** Funções, parâmetros, `return`, chamada de função

Crie um programa com as seguintes **funções** definidas por você:

1. `calcular_area_retangulo(largura, altura)` → retorna a área (largura × altura)
2. `calcular_perimetro_retangulo(largura, altura)` → retorna o perímetro (2 × (largura + altura))
3. `calcular_area_circulo(raio)` → retorna a área (π × raio²), use `3.14159` para π
4. `calcular_hipotenusa(cateto_a, cateto_b)` → retorna a hipotenusa usando Pitágoras

Depois de definir as funções, chame **todas elas** com valores que você escolher e exiba os resultados.

> 💡 **Dica:** Para raiz quadrada, você pode usar `** 0.5` (potência de 0.5) ou importar `import math` e usar `math.sqrt()`.

---

## Exercício 10 — Calculadora com Menu

**Tema:** Funções, `while`, condicionais, organização de código

Crie uma **calculadora interativa** com menu de opções. O programa deve:

1. Exibir um menu com as opções: `[1] Somar  [2] Subtrair  [3] Multiplicar  [4] Dividir  [0] Sair`
2. Pedir dois números após o usuário escolher a operação
3. Exibir o resultado
4. Voltar ao menu automaticamente após cada operação
5. Encerrar apenas quando o usuário escolher a opção `0`
6. Cada operação deve ser uma **função separada**
7. Tratar o caso de divisão por zero com uma mensagem de erro

**Exemplo de saída esperada:**
```
=== CALCULADORA ===
[1] Somar
[2] Subtrair
[3] Multiplicar
[4] Dividir
[0] Sair

Escolha: 1
Primeiro número: 15
Segundo número: 7
Resultado: 15 + 7 = 22

=== CALCULADORA ===
...
```

---

## 🏆 Desafio — Calculadora de IMC

**Tema:** Tudo do nível básico junto

Crie um programa completo de **cálculo de IMC** (Índice de Massa Corporal) que:

1. Peça o **nome**, o **peso** (em kg) e a **altura** (em metros) do usuário
2. Calcule o IMC com a fórmula: `IMC = peso ÷ (altura × altura)`
3. Classifique o resultado segundo a tabela:

   | IMC | Classificação |
   |-----|---------------|
   | Abaixo de 18.5 | Abaixo do peso |
   | 18.5 a 24.9 | Peso normal |
   | 25.0 a 29.9 | Sobrepeso |
   | 30.0 a 34.9 | Obesidade grau I |
   | 35.0 a 39.9 | Obesidade grau II |
   | 40.0 ou mais | Obesidade grau III |

4. Exiba um resumo completo com nome, peso, altura, IMC (com 2 casas decimais) e classificação
5. **Bônus:** coloque tudo dentro de funções bem organizadas (`calcular_imc`, `classificar_imc`, `exibir_resultado`)
6. **Super bônus:** use um loop `while` para permitir calcular o IMC de várias pessoas sem reiniciar o programa

---

> ✅ Terminou todos? Parabéns! Agora avance para `../intermediario/conteudo.md`
