# 🌐 HTML e CSS — Nível Básico

> Antes de qualquer código, entenda o que você está construindo.
> Toda página que você acessa no navegador — YouTube, Instagram,
> Google — é feita com HTML e CSS. Você está prestes a aprender
> as peças fundamentais de tudo isso.

---

## 📌 Índice

1. [O que é HTML?](#1-o-que-é-html)
2. [A Estrutura de Toda Página](#2-a-estrutura-de-toda-página)
3. [Tags de Texto](#3-tags-de-texto)
4. [Links — Conectando Páginas](#4-links--conectando-páginas)
5. [Imagens](#5-imagens)
6. [Listas](#6-listas)
7. [Comentários](#7-comentários)
8. [O que é CSS?](#8-o-que-é-css)
9. [Como Conectar CSS ao HTML](#9-como-conectar-css-ao-html)
10. [Seletores CSS](#10-seletores-css)
11. [Cores no CSS](#11-cores-no-css)
12. [Tipografia — Estilizando Texto](#12-tipografia--estilizando-texto)
13. [O Box Model — O Conceito Mais Importante do CSS](#13-o-box-model--o-conceito-mais-importante-do-css)

---

## 1. O que é HTML?

**HTML** significa *HyperText Markup Language* — Linguagem de Marcação
de Hipertexto. Não é uma linguagem de programação. É uma linguagem
de **marcação**: você "marca" pedaços de texto para dizer ao navegador
o que cada coisa é.

Pensa assim: imagine que você escreveu um texto num papel em branco.
O navegador não sabe o que é um título, o que é um parágrafo, o que
é um link. O HTML é como você **pega um marca-texto e grifa** cada
parte dizendo "isso aqui é um título", "isso aqui é um parágrafo".

### Como funciona uma Tag

Quase tudo em HTML usa **tags**. Uma tag tem:
- Uma **abertura**: `<nomedatag>`
- Um **conteúdo** no meio
- Um **fechamento**: `</nomedatag>` (note a barra `/`)

```html
<p>Isso é um parágrafo.</p>
```

Aqui, `<p>` abre o parágrafo e `</p>` fecha. O texto entre elas
é o conteúdo do parágrafo.

Algumas tags não têm conteúdo e se fecham sozinhas (chamadas de
**tags void** ou auto-fechadas):

```html
<br>       <!-- quebra de linha -->
<hr>       <!-- linha horizontal -->
<img>      <!-- imagem -->
```

### Atributos — Dando Informação Extra para as Tags

Tags podem ter **atributos** — informações extras que ficam DENTRO
da tag de abertura:

```html
<a href="https://google.com">Clique aqui</a>
```

- `href` é o **nome** do atributo
- `"https://google.com"` é o **valor** do atributo
- Um atributo tem sempre o formato: `nome="valor"`

---

## 2. A Estrutura de Toda Página

Toda página HTML válida tem a mesma estrutura base. É como a
"certidão de nascimento" que o navegador exige para entender
o arquivo:

```html
<!DOCTYPE html>
<html lang="pt-BR">
  <head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Título da Aba</title>
  </head>
  <body>
    <!-- Tudo que aparece na tela vai aqui -->
    <p>Olá, mundo!</p>
  </body>
</html>
```

### O que cada parte faz:

| Parte | O que é |
|-------|---------|
| `<!DOCTYPE html>` | Avisa ao navegador: "isso é HTML5" (versão atual do HTML) |
| `<html lang="pt-BR">` | Raiz da página. `lang` informa o idioma (ajuda leitores de tela e SEO) |
| `<head>` | "Cabeça" da página — informações que o navegador usa mas o usuário **não vê** |
| `<meta charset="UTF-8">` | Define o conjunto de caracteres — garante que ã, ç, é apareçam certo |
| `<meta name="viewport" ...>` | Garante que a página funcione em celulares |
| `<title>` | Texto que aparece na **aba do navegador** |
| `<body>` | "Corpo" da página — **tudo que o usuário vê** fica aqui |

> 💡 **Dica prática:** No VS Code, abra um arquivo `.html` vazio,
> digite `!` e pressione `Tab`. O VS Code gera toda essa estrutura
> automaticamente!

---

## 3. Tags de Texto

### Títulos — `<h1>` até `<h6>`

HTML tem 6 níveis de títulos. `h1` é o maior e mais importante;
`h6` é o menor. Pense como um documento Word:

- `<h1>` → Título principal do documento (use **apenas um** por página)
- `<h2>` → Seções principais
- `<h3>` → Subseções
- `<h4>` até `<h6>` → Hierarquias mais profundas (uso raro)

```html
<h1>Meu Blog de Receitas</h1>
<h2>Receitas de Bolo</h2>
<h3>Bolo de Chocolate</h3>
<p>Ingredientes: ...</p>
<h3>Bolo de Cenoura</h3>
<p>Ingredientes: ...</p>
<h2>Receitas de Torta</h2>
```

> ⚠️ **Importante:** Não escolha o nível do título pelo tamanho
> visual — o CSS cuida disso. Escolha pelo **significado hierárquico**
> do conteúdo. Um `<h1>` é importante para SEO e acessibilidade.

### Parágrafo — `<p>`

O elemento mais comum. Cria um bloco de texto com espaço acima e
abaixo automaticamente:

```html
<p>
  Este é um parágrafo normal. Você pode escrever
  muito texto aqui. Quebras de linha no código
  são ignoradas pelo navegador.
</p>

<p>Este é um segundo parágrafo. Note o espaço entre eles.</p>
```

### Negrito e Itálico

```html
<!-- Negrito com significado semântico (importante!) -->
<strong>Este texto é importante!</strong>

<!-- Negrito puramente visual (sem significado) -->
<b>Este texto é negrito visual.</b>

<!-- Itálico com significado semântico (ênfase) -->
<em>Este texto tem ênfase.</em>

<!-- Itálico puramente visual -->
<i>Este texto é itálico visual.</i>
```

> 💡 Prefira `<strong>` e `<em>` no lugar de `<b>` e `<i>`.
> Eles têm significado para leitores de tela e buscadores.

### Outros Elementos de Texto

```html
<!-- Texto sublinhado -->
<u>Texto sublinhado</u>

<!-- Texto riscado (deletado) -->
<del>Preço antigo: R$100</del> Preço novo: R$80

<!-- Texto em destaque (como marca-texto amarelo) -->
<mark>Esse trecho foi destacado!</mark>

<!-- Código inline -->
<code>console.log("olá")</code>

<!-- Quebra de linha forçada (use com moderação!) -->
Linha um<br>Linha dois

<!-- Linha horizontal separadora -->
<hr>
```

---

## 4. Links — Conectando Páginas

Links são criados com a tag `<a>` (de *anchor* = âncora). O atributo
`href` (*Hypertext REFerence*) define o destino:

```html
<!-- Link para outro site -->
<a href="https://www.google.com">Ir para o Google</a>

<!-- Link para outra página do SEU site -->
<a href="contato.html">Página de Contato</a>

<!-- Link para uma seção da MESMA página (âncora) -->
<a href="#sobre">Ir para a seção Sobre</a>

<!-- A seção que vai receber o link: -->
<h2 id="sobre">Sobre Mim</h2>

<!-- Abrir em nova aba -->
<a href="https://www.google.com" target="_blank" rel="noopener noreferrer">
  Abrir Google em nova aba
</a>
```

> ⚠️ Sempre use `rel="noopener noreferrer"` junto com
> `target="_blank"`. Isso é uma **boa prática de segurança**.

### Link de E-mail e Telefone

```html
<!-- Abre o app de e-mail do usuário -->
<a href="mailto:seuemail@email.com">Enviar e-mail</a>

<!-- Abre o discador do celular -->
<a href="tel:+5511999999999">Ligar agora</a>
```

---

## 5. Imagens

A tag `<img>` insere imagens. Ela é **void** (não tem fechamento).
Os dois atributos essenciais são `src` e `alt`:

```html
<!-- Imagem local (arquivo na mesma pasta) -->
<img src="foto.jpg" alt="Foto de perfil de Luiz sorrindo">

<!-- Imagem em subpasta -->
<img src="imagens/logo.png" alt="Logo da empresa">

<!-- Imagem da internet (URL) -->
<img src="https://site.com/imagem.jpg" alt="Descrição da imagem">

<!-- Com tamanho definido -->
<img src="foto.jpg" alt="Foto" width="300" height="200">
```

### Por que o `alt` é tão importante?

O atributo `alt` (*alternative text*) é exibido:
- Quando a imagem **não carrega** (link quebrado)
- Por **leitores de tela** (para pessoas com deficiência visual)
- Pelos **buscadores** (Google usa para entender imagens)

Sempre descreva o que está na imagem de forma útil:

```html
<!-- ❌ Ruim — não descreve nada -->
<img src="foto.jpg" alt="imagem">
<img src="foto.jpg" alt="foto123.jpg">

<!-- ✅ Bom — descreve o conteúdo -->
<img src="foto.jpg" alt="Cachorro marrom brincando na praia">

<!-- Para imagens puramente decorativas, use alt vazio -->
<img src="divider.png" alt="">
```

---

## 6. Listas

HTML tem dois tipos de lista: **não-ordenada** (com bolinhas) e
**ordenada** (com números). Cada item usa a tag `<li>`.

### Lista Não-Ordenada — `<ul>` (unordered list)

```html
<h3>Ingredientes para bolo:</h3>
<ul>
  <li>2 xícaras de farinha</li>
  <li>1 xícara de açúcar</li>
  <li>3 ovos</li>
  <li>1/2 xícara de leite</li>
</ul>
```

Resultado visual:
```
Ingredientes para bolo:
• 2 xícaras de farinha
• 1 xícara de açúcar
• 3 ovos
• 1/2 xícara de leite
```

### Lista Ordenada — `<ol>` (ordered list)

```html
<h3>Como fazer o bolo:</h3>
<ol>
  <li>Pré-aqueça o forno a 180°C</li>
  <li>Misture os ingredientes secos</li>
  <li>Adicione os ovos e o leite</li>
  <li>Despeje na forma e leve ao forno</li>
  <li>Asse por 40 minutos</li>
</ol>
```

Resultado visual:
```
Como fazer o bolo:
1. Pré-aqueça o forno a 180°C
2. Misture os ingredientes secos
3. Adicione os ovos e o leite
...
```

### Listas Aninhadas (lista dentro de lista)

```html
<ul>
  <li>Frutas
    <ul>
      <li>Maçã</li>
      <li>Banana</li>
    </ul>
  </li>
  <li>Legumes
    <ul>
      <li>Cenoura</li>
      <li>Brócolis</li>
    </ul>
  </li>
</ul>
```

---

## 7. Comentários

Comentários em HTML são textos que o **navegador ignora** — servem
para você deixar anotações no código:

```html
<!-- Isso é um comentário de linha única -->

<!--
  Isso é um comentário
  de múltiplas linhas.
  Muito útil para desabilitar código temporariamente.
-->

<header>
  <!-- TODO: adicionar logo aqui depois -->
</header>
```

---

## 8. O que é CSS?

Enquanto o HTML define **o quê** existe na página (estrutura e
conteúdo), o CSS (*Cascading Style Sheets* = Folhas de Estilo
em Cascata) define **como** cada coisa aparece (visual e layout).

Pense assim:
- HTML é o **esqueleto** de uma pessoa (estrutura)
- CSS é a **roupa e aparência** (visual)
- JavaScript (que você verá depois) é os **músculos** (comportamento)

Sem CSS, uma página HTML tem o estilo padrão do navegador — texto
preto, fundo branco, links azuis sublinhados. Com CSS você tem
controle total sobre cada detalhe visual.

### Anatomia de uma Regra CSS

```css
seletor {
  propriedade: valor;
  propriedade: valor;
}
```

Exemplo real:

```css
p {
  color: red;
  font-size: 18px;
}
```

Leitura: *"Para todos os elementos `<p>`, aplique: cor vermelha,
tamanho de fonte 18 pixels."*

- **Seletor**: diz QUEM vai receber o estilo (`p` = todos os parágrafos)
- **Propriedade**: o que você quer mudar (`color`, `font-size`)
- **Valor**: o valor da propriedade (`red`, `18px`)
- Cada declaração termina com `;` (ponto e vírgula)
- As declarações ficam dentro de `{ }` (chaves)

---

## 9. Como Conectar CSS ao HTML

Existem 3 formas de aplicar CSS. Aprenda as 3, mas use principalmente
a **forma 1** (arquivo externo):

### Forma 1 — Arquivo CSS Externo ✅ (Recomendado)

Crie um arquivo `style.css` separado e link no `<head>` do HTML:

```html
<!-- no arquivo HTML -->
<head>
  <link rel="stylesheet" href="style.css">
</head>
```

```css
/* no arquivo style.css */
body {
  background-color: #f0f0f0;
  font-family: Arial, sans-serif;
}
```

**Vantagem:** Um único arquivo CSS pode estilizar VÁRIAS páginas HTML.
Se você mudar a cor principal do site, muda em um lugar só.

### Forma 2 — CSS Interno (na própria página)

```html
<head>
  <style>
    p {
      color: blue;
    }
  </style>
</head>
```

**Quando usar:** Apenas para testes rápidos ou páginas muito simples
que nunca terão um segundo arquivo HTML.

### Forma 3 — CSS Inline (diretamente na tag) ❌ (Evite)

```html
<p style="color: red; font-size: 20px;">Texto vermelho</p>
```

**Evite este método.** Mistura estrutura com estilo, é difícil de
manter e tem a maior prioridade (sobrescreve tudo), o que causa
confusão. Existe, mas dificilmente deve ser usado.

---

## 10. Seletores CSS

Seletores são a parte do CSS que diz **quais elementos** vão receber
o estilo. Este é um dos conceitos mais importantes do CSS.

### Seletor de Elemento (Tag)

Seleciona **todos** os elementos daquele tipo na página:

```css
/* Todos os parágrafos ficam cinza */
p {
  color: #555555;
}

/* Todos os h1 ficam grandes e azuis */
h1 {
  font-size: 48px;
  color: #1a73e8;
}

/* Todos os links ficam sem sublinhado */
a {
  text-decoration: none;
}
```

### Seletor de Classe — `.nomeDaClasse`

Uma classe é um **nome que você mesmo inventa** e aplica em qualquer
elemento com o atributo `class`. Começa com ponto no CSS:

```html
<!-- HTML: aplicando uma classe -->
<p class="destaque">Este parágrafo é especial!</p>
<p>Este é normal.</p>
<h2 class="destaque">Este título também é especial!</h2>
```

```css
/* CSS: estilizando a classe */
.destaque {
  color: orange;
  font-weight: bold;
  background-color: #fff8e1;
}
```

**Um elemento pode ter várias classes** (separe com espaço):

```html
<p class="destaque grande centralizado">Texto com 3 classes</p>
```

```css
.destaque   { color: orange; }
.grande     { font-size: 24px; }
.centralizado { text-align: center; }
```

### Seletor de ID — `#nomeDoId`

Um ID é um identificador **único** na página — nenhum outro elemento
pode ter o mesmo ID. Começa com `#` no CSS:

```html
<!-- HTML: aplicando um ID -->
<header id="topo">
  <h1>Meu Site</h1>
</header>
```

```css
/* CSS: estilizando pelo ID */
#topo {
  background-color: #333;
  color: white;
  padding: 20px;
}
```

> 💡 **Regra prática:**
> - Use **classes** para estilo (você pode reutilizar em vários elementos)
> - Use **IDs** para identificar elementos únicos (links âncora, JavaScript)
> - **Nunca repita** o mesmo ID na mesma página

### Seletor Universal

```css
/* Seleciona TODOS os elementos */
* {
  box-sizing: border-box;  /* você vai entender isso em breve! */
}
```

### Agrupando Seletores

```css
/* Aplica o mesmo estilo para h1, h2 E h3 */
h1, h2, h3 {
  font-family: Georgia, serif;
  color: #222;
}
```

---

## 11. Cores no CSS

O CSS aceita cores em vários formatos. Aprenda todos:

### Nome das Cores (color name)

```css
p { color: red; }
div { background-color: lightblue; }
```

Existem 140 nomes de cores predefinidos em inglês. São fáceis,
mas limitados para design profissional.

### Hexadecimal — `#RRGGBB`

O formato mais usado. Cada par de letras/números representa a
intensidade de Vermelho (R), Verde (G) e Azul (B):

```css
/* #000000 = preto (zero de tudo) */
/* #ffffff = branco (máximo de tudo) */
/* #ff0000 = vermelho puro */

p    { color: #333333; }        /* cinza escuro */
body { background: #f5f5f5; }  /* cinza bem claro */
a    { color: #1a73e8; }        /* azul do Google */
```

> 💡 Quando os pares se repetem, você pode abreviar: `#333333` → `#333`

### RGB — `rgb(r, g, b)`

Cada canal vai de 0 a 255:

```css
p { color: rgb(51, 51, 51); }          /* cinza escuro */
div { background: rgb(245, 245, 245); } /* cinza claro */
```

### RGBA — `rgba(r, g, b, alpha)`

Igual ao RGB, mas com um quarto valor: a **transparência** (de 0 a 1):

```css
/* 0 = totalmente transparente, 1 = totalmente opaco */
div { background: rgba(0, 0, 0, 0.5); }   /* preto 50% transparente */
div { background: rgba(255, 0, 0, 0.2); } /* vermelho bem suave */
```

### HSL — `hsl(matiz, saturação%, luminosidade%)`

Mais intuitivo para criar variações de cor:

```css
/* Matiz: 0-360° (ângulo no círculo cromático)
   Saturação: 0% = cinza, 100% = cor pura
   Luminosidade: 0% = preto, 50% = normal, 100% = branco */

p { color: hsl(220, 80%, 40%); }  /* azul escuro */
p { color: hsl(220, 80%, 60%); }  /* azul médio */
p { color: hsl(220, 80%, 80%); }  /* azul claro */
```

---

## 12. Tipografia — Estilizando Texto

### `font-family` — Fonte

```css
/* Define a fonte. Sempre liste alternativas (fallback) */
body {
  font-family: "Roboto", Arial, sans-serif;
}
/* Se Roboto não estiver instalada → usa Arial
   Se Arial não estiver → usa a sans-serif padrão do sistema */
```

#### Usando Google Fonts (fontes gratuitas)

1. Acesse [fonts.google.com](https://fonts.google.com)
2. Escolha uma fonte, clique em "Get font" → "Get embed code"
3. Cole o `<link>` no seu `<head>` **antes** do seu CSS:

```html
<head>
  <link href="https://fonts.googleapis.com/css2?family=Roboto:wght@400;700&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="style.css">
</head>
```

```css
body {
  font-family: "Roboto", sans-serif;
}
```

### `font-size` — Tamanho

```css
p      { font-size: 16px; }   /* pixels — absoluto */
p      { font-size: 1rem; }   /* relativo ao tamanho padrão do browser (16px) */
p      { font-size: 1.2em; }  /* relativo ao tamanho do elemento pai */
p      { font-size: 120%; }   /* percentual do pai */
```

> 💡 Prefira `rem` para tamanhos de fonte. É relativo ao tamanho
> base do navegador (16px) e facilita acessibilidade.

### `font-weight` — Espessura

```css
p { font-weight: normal; }   /* = 400 */
p { font-weight: bold; }     /* = 700 */
p { font-weight: 300; }      /* fino */
p { font-weight: 800; }      /* extra negrito */
/* Valores válidos: 100, 200, 300, 400, 500, 600, 700, 800, 900 */
```

### `line-height` — Altura da Linha (Espaçamento entre linhas)

```css
/* Sem unidade = múltiplo do font-size (recomendado) */
p { line-height: 1.6; }  /* espaçamento confortável para leitura */
```

### `text-align` — Alinhamento

```css
p { text-align: left; }    /* padrão */
p { text-align: center; }
p { text-align: right; }
p { text-align: justify; } /* alinha em ambos os lados */
```

### `text-decoration` — Decoração

```css
a { text-decoration: none; }          /* remove sublinhado */
a { text-decoration: underline; }     /* sublinhado */
p { text-decoration: line-through; }  /* riscado */
```

### `text-transform` — Transformação

```css
h1 { text-transform: uppercase; }    /* TUDO EM MAIÚSCULO */
p  { text-transform: lowercase; }    /* tudo em minúsculo */
h2 { text-transform: capitalize; }   /* Primeira Letra Maiúscula */
```

### `letter-spacing` e `word-spacing`

```css
h1 { letter-spacing: 2px; }   /* espaço entre letras */
p  { word-spacing: 5px; }     /* espaço entre palavras */
```

---

## 13. O Box Model — O Conceito Mais Importante do CSS

Este é, sem dúvida, o conceito mais importante do CSS.
Se você entender o Box Model, vai entender por que as coisas
ficam onde ficam na tela.

**Todo elemento HTML é uma caixa retangular.** Cada caixa tem
4 camadas, de dentro para fora:

```
┌─────────────────────────────────────────┐
│               MARGIN                    │  ← espaço FORA do elemento
│   ┌─────────────────────────────────┐   │
│   │            BORDER               │   │  ← borda do elemento
│   │   ┌─────────────────────────┐   │   │
│   │   │         PADDING         │   │   │  ← espaço DENTRO, entre borda e conteúdo
│   │   │   ┌─────────────────┐   │   │   │
│   │   │   │    CONTEÚDO     │   │   │   │  ← o texto, imagem, etc.
│   │   │   └─────────────────┘   │   │   │
│   │   └─────────────────────────┘   │   │
│   └─────────────────────────────────┘   │
└─────────────────────────────────────────┘
```

### `margin` — Espaço FORA do elemento

Cria espaço **entre** um elemento e os outros:

```css
p {
  margin: 20px;             /* 20px em todos os 4 lados */
  margin: 10px 20px;        /* 10px cima/baixo, 20px esquerda/direita */
  margin: 10px 20px 15px 5px; /* cima, direita, baixo, esquerda (sentido horário) */

  /* Ou cada lado separado: */
  margin-top: 10px;
  margin-right: 20px;
  margin-bottom: 10px;
  margin-left: 20px;
}

/* Centralizar elemento horizontalmente */
div {
  width: 800px;
  margin: 0 auto;  /* auto = divide o espaço igualmente nos dois lados */
}
```

### `padding` — Espaço DENTRO do elemento

Cria espaço entre a **borda** e o **conteúdo** do elemento:

```css
/* A sintaxe é idêntica à do margin */
button {
  padding: 10px 20px;  /* 10px cima/baixo, 20px esquerda/direita */
}

div {
  padding: 20px;       /* "respira" — o conteúdo fica afastado da borda */
}
```

### `border` — A Borda

```css
div {
  border: 2px solid #333;       /* largura, estilo, cor */
  border: 1px dashed red;       /* tracejada */
  border: 3px dotted blue;      /* pontilhada */

  /* Ou cada lado separado: */
  border-top: 2px solid #ccc;
  border-bottom: none;

  /* Arredondando os cantos: */
  border-radius: 8px;           /* canto levemente arredondado */
  border-radius: 50%;           /* transforma em círculo (se width = height) */
}
```

### `width` e `height` — Largura e Altura

```css
div {
  width: 300px;        /* largura fixa */
  height: 200px;       /* altura fixa */
  width: 80%;          /* 80% do elemento pai */
  max-width: 1200px;   /* largura máxima (nunca passa disso) */
  min-height: 100px;   /* altura mínima */
}
```

### `box-sizing` — Comportamento do Box Model

Por padrão, `width` define apenas a largura do **conteúdo**, sem
contar padding e border. Isso é contraintuitivo.

```css
/* Problema: */
div {
  width: 200px;
  padding: 20px;
  border: 5px solid black;
  /* largura real = 200 + 20 + 20 + 5 + 5 = 250px! Confuso. */
}

/* Solução: usar box-sizing: border-box */
* {
  box-sizing: border-box;
  /* Agora width INCLUI padding e border */
  /* width: 200px = largura total = 200px. Sempre! */
}
```

> 💡 **Regra de ouro:** Sempre coloque `* { box-sizing: border-box; }`
> no início de todo arquivo CSS. Isso evita uma enorme fonte de confusão.

### `background-color` e `background-image`

```css
div {
  background-color: #f0f4ff;             /* cor sólida */
  background-color: transparent;          /* sem fundo (padrão) */

  background-image: url("imagem.jpg");   /* imagem de fundo */
  background-size: cover;    /* preenche o container sem distorcer */
  background-position: center; /* centraliza a imagem */
  background-repeat: no-repeat; /* não repete a imagem */
}
```

---

## 🔑 Resumo Rápido

| Conceito | O que é | Exemplo |
|----------|---------|---------|
| Tag HTML | Marca um elemento | `<p>texto</p>` |
| Atributo | Info extra na tag | `href="url"` |
| Seletor | Quem recebe o estilo | `p`, `.classe`, `#id` |
| Propriedade | O que mudar | `color`, `font-size` |
| Box Model | Toda tag é uma caixa | margin > border > padding > conteúdo |
| margin | Espaço fora | Afasta dos vizinhos |
| padding | Espaço dentro | Afasta o conteúdo da borda |

---

## ➡️ Próximo Passo

Com esses fundamentos, você já consegue criar páginas estáticas
simples e estilizadas. Faça os exercícios para fixar cada conceito
antes de avançar para o nível intermediário, onde você aprenderá
**Flexbox**, **formulários** e **HTML semântico**.
