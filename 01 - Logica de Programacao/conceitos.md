# 🧠 Lógica de Programação

A lógica de programação é a base de tudo. Antes de aprender qualquer linguagem,
você precisa entender COMO pensar para resolver problemas.

---

## 📌 Conceitos Fundamentais

### 1. Variáveis
Uma variável é uma "caixinha" que guarda um valor na memória.
- Tem um **nome** (identificador)
- Tem um **tipo** (número, texto, verdadeiro/falso...)
- Tem um **valor**

```
nome = "Luiz"
idade = 20
altura = 1.75
estudando = verdadeiro
```

### 2. Tipos de Dados
| Tipo | Descrição | Exemplo |
|------|-----------|---------|
| Inteiro (int) | Números sem decimal | 42, -7, 0 |
| Real (float) | Números com decimal | 3.14, -0.5 |
| Texto (string) | Sequência de caracteres | "Olá", "abc" |
| Booleano (bool) | Verdadeiro ou Falso | true, false |

### 3. Operadores

**Aritméticos:**
```
+   → Soma
-   → Subtração
*   → Multiplicação
/   → Divisão
%   → Resto da divisão (módulo)
**  → Potência
```

**Comparação:**
```
==  → Igual a
!=  → Diferente de
>   → Maior que
<   → Menor que
>=  → Maior ou igual
<=  → Menor ou igual
```

**Lógicos:**
```
E (AND)  → Ambos devem ser verdadeiros
OU (OR)  → Pelo menos um deve ser verdadeiro
NÃO (NOT) → Inverte o valor
```

### 4. Estruturas Condicionais (SE/ENTÃO)
Permitem que o programa tome decisões.

```
SE (condição) ENTÃO
    faça isso
SENÃO SE (outra condição) ENTÃO
    faça aquilo
SENÃO
    faça outra coisa
FIM SE
```

**Exemplo:**
```
idade = 18

SE (idade >= 18) ENTÃO
    escreva "Pode entrar!"
SENÃO
    escreva "Menor de idade, não pode entrar."
FIM SE
```

### 5. Estruturas de Repetição (LOOPS)

**ENQUANTO (While) — repete enquanto condição for verdadeira:**
```
contador = 0
ENQUANTO (contador < 5) FAÇA
    escreva contador
    contador = contador + 1
FIM ENQUANTO
```

**PARA (For) — repete um número definido de vezes:**
```
PARA i DE 1 ATÉ 10 FAÇA
    escreva i
FIM PARA
```

### 6. Funções/Procedimentos
São blocos de código reutilizáveis com um nome.

```
FUNÇÃO somar(a, b)
    resultado = a + b
    RETORNE resultado
FIM FUNÇÃO

total = somar(5, 3)   → total = 8
```

---

## 🏋️ Exercícios para Praticar

Resolva em pseudocódigo primeiro, depois implemente na linguagem de sua escolha.

### Nível Iniciante
1. Leia dois números e mostre a soma, subtração, multiplicação e divisão
2. Verifique se um número é par ou ímpar
3. Mostre todos os números de 1 a 100
4. Calcule a média de 3 notas e diga se o aluno passou (média >= 7)
5. Leia 5 números e mostre o maior e o menor

### Nível Intermediário
6. Mostre a tabuada de um número escolhido pelo usuário
7. Verifique se um número é primo
8. Calcule o fatorial de um número
9. Converta temperatura de Celsius para Fahrenheit e vice-versa
10. Crie uma calculadora simples com menu de opções

### Nível Avançado
11. Verifique se uma palavra é um palíndromo
12. Gere os N primeiros números da sequência de Fibonacci
13. Ordene uma lista de 10 números (implemente o Bubble Sort)
14. Implemente uma calculadora com histórico de operações
15. Crie um jogo de adivinhação (o computador pensa em um número)

---

## 📝 Meus Exercícios Resolvidos

*Crie arquivos como `exercicio_01.py`, `exercicio_02.js`, etc. nesta pasta!*
