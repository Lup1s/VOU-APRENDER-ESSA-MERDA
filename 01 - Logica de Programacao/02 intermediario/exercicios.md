# 🟡 Exercícios — Nível Intermediário

> **Regras:**
> - Crie um arquivo `.py` para cada exercício: `ex01.py`, `ex02.py`...
> - Não avance se tiver dúvida — volte ao `conteudo.md` e revise
> - Se travar em um exercício por mais de 30 min, releia o conteúdo relacionado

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

## Exercício 01 — Classificador Completo

**Tema:** Condicionais aninhadas, operadores lógicos

Crie um programa que leia a **nota** (0-10) e a **frequência** (0-100%) de um aluno e determine a situação final, respeitando **todas** as regras abaixo ao mesmo tempo:

- Para ser aprovado diretamente: nota ≥ 7 **E** frequência ≥ 75%
- Para ir para recuperação: nota entre 5 e 6.9 **E** frequência ≥ 75%
- Reprovado por nota: nota < 5 (independente da frequência)
- Reprovado por falta: frequência < 75% (independente da nota)
- Reprovado por ambos: nota < 5 **E** frequência < 75%

O programa deve exibir a situação exata do aluno com uma mensagem explicando o motivo.

> 💡 Use condicionais aninhadas: verifique a frequência primeiro, depois a nota.

---

## Exercício 02 — Triângulos de Estrelas

**Tema:** Loops aninhados, `range()` com diferentes parâmetros

Crie um programa que exiba os **4 padrões** de triângulos abaixo. O tamanho (número de linhas) deve ser pedido ao usuário.

**Para N = 5:**
```
Padrão 1 (crescente):    Padrão 2 (decrescente):
*                        *****
**                       ****
***                      ***
****                     **
*****                    *

Padrão 3 (pirâmide):     Padrão 4 (pirâmide invertida):
    *                    *********
   ***                    *******
  *****                    *****
 *******                    ***
*********                    *
```

> 💡 Para a pirâmide, você precisa imprimir espaços antes das estrelas. Pense na relação entre o número da linha e a quantidade de espaços.

---

## Exercício 03 — Tabuada Completa (Matriz)

**Tema:** Loops aninhados, formatação de saída, alinhamento

Crie um programa que exiba a **tabela de multiplicação completa** de 1 a 10, formatada como uma grade com alinhamento correto, como no exemplo abaixo:

```
     1    2    3    4    5    6    7    8    9   10
1    1    2    3    4    5    6    7    8    9   10
2    2    4    6    8   10   12   14   16   18   20
...
10  10   20   30   40   50   60   70   80   90  100
```

> 💡 Use `:4` ou `:5` no f-string para alinhar os números. Ex: `f"{valor:4}"`.

---

## Exercício 04 — Adivinhe a Letra

**Tema:** Loop `while True`, `break`, `continue`, contadores

Crie um jogo onde:
1. O programa escolhe uma letra aleatória do alfabeto (use `import random` e `random.choice("abcdefghijklmnopqrstuvwxyz")`)
2. O usuário tem **5 tentativas** para adivinhar a letra
3. A cada tentativa errada, o programa diz se a letra secreta vem **antes** ou **depois** (alfabeticamente) da tentativa
4. Use `break` para sair quando acertar
5. Use `continue` para voltar ao início do loop se o usuário digitar mais de um caractere (entrada inválida)
6. Ao final, informe se ganhou ou perdeu e revele a letra

---

## Exercício 05 — Filtro de Lista

**Tema:** Listas, `for`, `if`, `append`, acumuladores

Crie um programa que:
1. Leia **10 números inteiros** do usuário e armazene em uma lista
2. Crie e exiba **3 novas listas** derivadas da original:
   - Lista dos números **pares**
   - Lista dos números **ímpares**
   - Lista dos números **negativos**
3. Exiba também a **soma**, **média**, **maior** e **menor** valor da lista original
4. **Bônus:** exiba a lista original ordenada do menor para o maior, sem modificar a original

> 💡 Para não modificar a original ao ordenar, use `sorted(lista)` ao invés de `lista.sort()`.

---

## Exercício 06 — Funções com Listas

**Tema:** Funções, listas como parâmetro, retorno múltiplo

Crie um programa com as seguintes funções (cada uma recebe uma lista de números):

1. `calcular_media(lista)` → retorna a média
2. `encontrar_maximo(lista)` → retorna o maior valor **sem usar `max()`** (faça o loop manualmente)
3. `encontrar_minimo(lista)` → retorna o menor valor **sem usar `min()`**
4. `contar_positivos(lista)` → retorna quantos números são positivos
5. `remover_duplicatas(lista)` → retorna uma nova lista sem valores repetidos

Depois crie uma lista com pelo menos 15 números (incluindo repetições e negativos) e chame todas as funções, exibindo os resultados.

---

## Exercício 07 — Análise de Texto

**Tema:** Strings, métodos de string, loops, condicionais

Crie um programa que:
1. Peça ao usuário para digitar uma **frase** (pode ser qualquer texto)
2. Analise a frase e exiba:
   - Quantidade total de **caracteres** (com e sem espaços)
   - Quantidade de **palavras**
   - Quantidade de **vogais** (a, e, i, o, u — maiúsculas e minúsculas)
   - A frase em **maiúsculas** e em **minúsculas**
   - A frase com cada palavra começando em **maiúscula**
   - Se a frase é um **palíndromo** (se lida ao contrário é igual — ignore espaços e capitalização)

**Exemplo de palíndromo:** "A sacada da casa" → sem espaços e em minúsculas: "asacadadacasa" → lendo ao contrário: "asacadadacasa" → é palíndromo!

---

## Exercício 08 — Lista de Compras Interativa

**Tema:** Listas, `while True`, `break`, menu de opções, funções

Crie uma **lista de compras interativa** com as seguintes funcionalidades em um menu:

```
[1] Adicionar item
[2] Remover item (por nome)
[3] Ver lista completa
[4] Verificar se item está na lista
[5] Limpar lista
[0] Sair
```

Requisitos:
- Não permitir adicionar itens em branco
- Não permitir adicionar o mesmo item duas vezes (verificar antes de adicionar)
- Avisar quando tentar remover um item que não existe
- Cada funcionalidade deve ser uma **função separada**

---

## Exercício 09 — Matriz de Notas

**Tema:** Listas de listas (matrizes), loops aninhados, funções

Crie um programa para gerenciar notas de uma turma usando uma **matriz**:

1. Pergunte quantos alunos (linhas) e quantas provas (colunas) existem
2. Leia o nome de cada aluno e suas notas
3. Para cada aluno, calcule e exiba a **média**
4. Exiba o nome do aluno com a **maior média** (melhor da turma)
5. Calcule a **média geral** da turma
6. Para cada prova, calcule a **média da prova** (média de todos os alunos naquela prova)

---

## Exercício 10 — Cifra de César

**Tema:** Strings, `ord()`, `chr()`, loops, funções, parâmetros

A Cifra de César é uma técnica de criptografia simples: cada letra é substituída pela letra N posições adiante no alfabeto.

Exemplo com deslocamento 3: `"abc"` → `"def"`, `"xyz"` → `"abc"` (volta pro início)

Crie duas funções:
1. `cifrar(texto, deslocamento)` → retorna o texto criptografado
2. `decifrar(texto, deslocamento)` → retorna o texto original

Requisitos:
- Preservar letras maiúsculas e minúsculas
- Não alterar caracteres que não são letras (espaços, pontuação, números)
- Use `ord()` para pegar o número da letra e `chr()` para converter de volta

> 💡 `ord('a')` = 97, `ord('z')` = 122. Para "circular" o alfabeto: use `% 26`.

---

## 🏆 Desafio — Sistema de Agenda de Contatos

**Tema:** Tudo do nível intermediário junto

Crie um sistema completo de **agenda de contatos** com as seguintes funcionalidades:

**Menu principal:**
```
[1] Adicionar contato
[2] Listar todos os contatos
[3] Buscar contato por nome
[4] Editar contato
[5] Remover contato
[6] Listar contatos em ordem alfabética
[0] Sair
```

**Cada contato deve ter:** nome, telefone e email

**Requisitos técnicos:**
- Use uma **lista de dicionários** para armazenar os contatos: `[{"nome": "...", "telefone": "...", "email": "..."}, ...]`
- Cada funcionalidade em uma **função separada**
- A busca deve funcionar mesmo se o usuário digitar em maiúscula/minúscula (case-insensitive)
- Não permitir dois contatos com o **mesmo nome**
- A listagem deve mostrar os contatos numerados

**Bônus:** adicione a funcionalidade de salvar e carregar a agenda de um arquivo `.txt`

---

> ✅ Terminou todos? Excelente! Agora avance para `../avancado/conteudo.md`
