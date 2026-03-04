# 🌐 HTML e CSS — Nível Intermediário

> **Pré-requisito:** Você já sabe criar a estrutura básica de uma página,
> usar as principais tags de texto, links, imagens, listas e aplicar
> estilos com seletores, cores e o box model.
>
> Agora você vai aprender a construir **páginas com estrutura semântica
> real**, criar **formulários** e dominar o **Flexbox** — a ferramenta
> mais importante para criar layouts modernos.

---

## 📌 Índice

1. [HTML Semântico — Significado na Estrutura](#1-html-semântico--significado-na-estrutura)
2. [Tabelas](#2-tabelas)
3. [Formulários](#3-formulários)
4. [Flexbox — O Layout Moderno](#4-flexbox--o-layout-moderno)
5. [Display — Como os Elementos se Comportam](#5-display--como-os-elementos-se-comportam)
6. [Position — Posicionamento Avançado](#6-position--posicionamento-avançado)
7. [Pseudo-classes — Estilos Condicionais](#7-pseudo-classes--estilos-condicionais)
8. [Pseudo-elementos](#8-pseudo-elementos)
9. [Variáveis CSS (Custom Properties)](#9-variáveis-css-custom-properties)
10. [Transições e Animações Básicas](#10-transições-e-animações-básicas)

---

## 1. HTML Semântico — Significado na Estrutura

No nível básico você aprendeu tags como `<div>` e `<span>`.
Essas tags são **neutras** — não dizem nada sobre o conteúdo.

O HTML5 introduziu **tags semânticas**: tags que descrevem o
**propósito** da seção que envolvem. Usar semântica corretamente:

1. **Ajuda buscadores** (Google entende melhor sua página)
2. **Melhora acessibilidade** (leitores de tela navegam pelos landmarks)
3. **Torna o código muito mais legível** para você e outros devs

### Antes (sem semântica — confuso)

```html
<div id="header">...</div>
<div id="nav">...</div>
<div id="main">
  <div class="article">...</div>
  <div class="sidebar">...</div>
</div>
<div id="footer">...</div>
```

### Depois (com semântica — muito mais claro)

```html
<header>...</header>
<nav>...</nav>
<main>
  <article>...</article>
  <aside>...</aside>
</main>
<footer>...</footer>
```

### As Tags Semânticas do HTML5

#### `<header>` — Cabeçalho

O cabeçalho de uma página **ou** de uma seção. Geralmente contém:
logotipo, título do site, menu de navegação.

```html
<header>
  <img src="logo.svg" alt="Logo da empresa">
  <h1>Nome do Site</h1>
  <nav>...</nav>
</header>
```

> ⚠️ Pode haver mais de um `<header>` na página (um no topo, um
> dentro de um `<article>`, por exemplo). Não confunda com `<head>`!

#### `<nav>` — Navegação

Agrupa os links de navegação **principais** do site:

```html
<nav>
  <ul>
    <li><a href="/">Início</a></li>
    <li><a href="/sobre">Sobre</a></li>
    <li><a href="/projetos">Projetos</a></li>
    <li><a href="/contato">Contato</a></li>
  </ul>
</nav>
```

#### `<main>` — Conteúdo Principal

O conteúdo **único e principal** da página. Só pode haver um por página:

```html
<main>
  <!-- Todo o conteúdo principal da página vai aqui -->
</main>
```

#### `<section>` — Seção Temática

Agrupa conteúdo relacionado por tema. Normalmente tem um título:

```html
<main>
  <section>
    <h2>Sobre Mim</h2>
    <p>Sou desenvolvedor web...</p>
  </section>

  <section>
    <h2>Meus Projetos</h2>
    <!-- lista de projetos -->
  </section>
</main>
```

#### `<article>` — Conteúdo Autônomo

Um conteúdo que **faz sentido sozinho**, fora do contexto da página.
Ideal para posts de blog, cards de notícia, produtos:

```html
<article>
  <header>
    <h2>Título do Post</h2>
    <time datetime="2026-03-03">3 de março de 2026</time>
  </header>
  <p>Conteúdo do post...</p>
  <footer>
    <a href="#">Ler mais</a>
  </footer>
</article>
```

#### `<aside>` — Conteúdo Lateral/Relacionado

Conteúdo relacionado ao principal, mas não essencial:
barra lateral, anúncios, links relacionados, biografia do autor:

```html
<main>
  <article>
    <h2>Post Principal</h2>
    <p>...</p>
  </article>

  <aside>
    <h3>Posts Relacionados</h3>
    <ul>
      <li><a href="#">Post A</a></li>
      <li><a href="#">Post B</a></li>
    </ul>
  </aside>
</main>
```

#### `<footer>` — Rodapé

O rodapé da página ou de uma seção:

```html
<footer>
  <p>© 2026 Meu Site. Todos os direitos reservados.</p>
  <nav>
    <a href="/privacidade">Privacidade</a>
    <a href="/termos">Termos de Uso</a>
  </nav>
</footer>
```

### `<div>` e `<span>` — Quando Usar?

- Use `<div>` quando precisar **agrupar** elementos para aplicar CSS,
  mas nenhuma tag semântica faz sentido para aquele contexto.
- Use `<span>` para estilizar **parte de um texto** inline.

```html
<!-- div: container sem significado semântico específico -->
<div class="card-container">
  <article>...</article>
  <article>...</article>
</div>

<!-- span: estilizar parte de um texto -->
<p>O preço é <span class="preco">R$ 49,90</span> por mês.</p>
```

---

## 2. Tabelas

Tabelas são para **dados tabulares** — informações que fazem sentido
em linhas e colunas (como uma planilha). Não use tabelas para criar
layouts de página (para isso existe Flexbox e Grid).

```html
<table>
  <thead>  <!-- cabeçalho da tabela -->
    <tr>   <!-- tr = table row (linha) -->
      <th>Nome</th>      <!-- th = table header (célula de cabeçalho) -->
      <th>Idade</th>
      <th>Cidade</th>
    </tr>
  </thead>
  <tbody>  <!-- corpo da tabela -->
    <tr>
      <td>Alice</td>     <!-- td = table data (célula normal) -->
      <td>28</td>
      <td>São Paulo</td>
    </tr>
    <tr>
      <td>Bruno</td>
      <td>34</td>
      <td>Rio de Janeiro</td>
    </tr>
  </tbody>
  <tfoot>  <!-- rodapé da tabela (opcional) -->
    <tr>
      <td colspan="3">Total: 2 pessoas</td>  <!-- colspan: mescla colunas -->
    </tr>
  </tfoot>
</table>
```

### Estilizando Tabelas com CSS

```css
table {
  width: 100%;
  border-collapse: collapse;  /* remove o espaço duplo entre bordas */
  font-family: Arial, sans-serif;
}

th, td {
  border: 1px solid #ddd;
  padding: 12px 16px;
  text-align: left;
}

th {
  background-color: #333;
  color: white;
  font-weight: bold;
}

/* Zebra striping — linhas alternadas */
tbody tr:nth-child(even) {
  background-color: #f9f9f9;
}

/* Efeito hover */
tbody tr:hover {
  background-color: #e8f0fe;
}
```

---

## 3. Formulários

Formulários permitem que o usuário **envie dados** para um servidor.
Por enquanto, o foco é na marcação HTML e estilização — o
processamento dos dados em servidor é assunto de back-end.

### Estrutura Básica

```html
<form action="/enviar" method="POST">
  <!-- Os campos do formulário vão aqui -->
  <button type="submit">Enviar</button>
</form>
```

- `action`: URL para onde os dados serão enviados
- `method`: `GET` (dados na URL, para buscas) ou `POST` (dados ocultos, para envios)

### Campos de Entrada — `<input>`

O `<input>` é a tag mais versátil dos formulários. Seu comportamento
muda completamente dependendo do `type`:

```html
<!-- Texto simples -->
<input type="text" placeholder="Digite seu nome">

<!-- E-mail (valida formato automaticamente no mobile) -->
<input type="email" placeholder="seuemail@email.com">

<!-- Senha (esconde os caracteres) -->
<input type="password" placeholder="Mínimo 8 caracteres">

<!-- Número -->
<input type="number" min="0" max="100" step="1">

<!-- Telefone -->
<input type="tel" placeholder="(11) 99999-9999">

<!-- Data -->
<input type="date">

<!-- Cor -->
<input type="color" value="#1a73e8">

<!-- Checkbox (múltipla escolha) -->
<input type="checkbox" id="aceito" name="aceito">
<label for="aceito">Aceito os termos de uso</label>

<!-- Radio (escolha única em grupo) -->
<input type="radio" id="masculino" name="genero" value="M">
<label for="masculino">Masculino</label>

<input type="radio" id="feminino" name="genero" value="F">
<label for="feminino">Feminino</label>

<!-- Range (slider) -->
<input type="range" min="0" max="100" value="50">

<!-- Campo de busca -->
<input type="search" placeholder="Buscar...">

<!-- Upload de arquivo -->
<input type="file" accept=".jpg,.png,.pdf">
```

### `<label>` — Rótulos de Campo

O `<label>` é essencial para acessibilidade. Ele associa um texto
descritivo ao seu campo. Ao clicar no label, o campo recebe foco:

```html
<!-- Método 1: label externo com for apontando para o id do input -->
<label for="nome">Nome completo:</label>
<input type="text" id="nome" name="nome">

<!-- Método 2: label envolvendo o input -->
<label>
  E-mail:
  <input type="email" name="email">
</label>
```

> 💡 Nunca crie um campo sem um `<label>` — é fundamental para
> acessibilidade e usabilidade.

### `<textarea>` — Texto de Múltiplas Linhas

```html
<label for="mensagem">Mensagem:</label>
<textarea
  id="mensagem"
  name="mensagem"
  rows="5"
  placeholder="Digite sua mensagem aqui..."
></textarea>
```

### `<select>` — Menu de Opções

```html
<label for="estado">Estado:</label>
<select id="estado" name="estado">
  <option value="">Selecione...</option>
  <option value="SP">São Paulo</option>
  <option value="RJ">Rio de Janeiro</option>
  <option value="MG">Minas Gerais</option>
  <optgroup label="Sul">
    <option value="PR">Paraná</option>
    <option value="SC">Santa Catarina</option>
    <option value="RS">Rio Grande do Sul</option>
  </optgroup>
</select>
```

### Atributos Importantes dos Campos

```html
<input
  type="text"
  id="nome"
  name="nome"
  placeholder="Ex: João Silva"    <!-- dica dentro do campo -->
  required                         <!-- campo obrigatório -->
  disabled                         <!-- campo desabilitado -->
  readonly                         <!-- somente leitura -->
  maxlength="50"                   <!-- máximo de caracteres -->
  minlength="3"                    <!-- mínimo de caracteres -->
  value="valor inicial"            <!-- valor pré-preenchido -->
  autocomplete="name"              <!-- ajuda o navegador a autocompletar -->
>
```

### Estilizando Formulários

```css
/* Container do campo */
.campo {
  display: flex;
  flex-direction: column;
  gap: 6px;
  margin-bottom: 20px;
}

label {
  font-weight: 600;
  color: #333;
  font-size: 0.9rem;
}

input[type="text"],
input[type="email"],
input[type="password"],
textarea,
select {
  padding: 10px 14px;
  border: 2px solid #ddd;
  border-radius: 6px;
  font-size: 1rem;
  font-family: inherit;       /* inputs não herdam a fonte por padrão! */
  transition: border-color 0.2s;
  outline: none;
}

/* Estado de foco */
input:focus,
textarea:focus,
select:focus {
  border-color: #1a73e8;
}

/* Estado inválido */
input:invalid {
  border-color: #e53935;
}

button[type="submit"] {
  background-color: #1a73e8;
  color: white;
  border: none;
  padding: 12px 24px;
  border-radius: 6px;
  font-size: 1rem;
  cursor: pointer;
  transition: background-color 0.2s;
}

button[type="submit"]:hover {
  background-color: #1557b0;
}
```

---

## 4. Flexbox — O Layout Moderno

Flexbox (*Flexible Box Layout*) resolve um problema histórico do CSS:
alinhar e distribuir elementos dentro de um container.

### Conceito Fundamental

Você define um **container flex** e todos os filhos diretos se tornam
**itens flex**. O container controla como os itens se organizam.

```html
<div class="container">    <!-- container flex -->
  <div class="item">A</div>  <!-- item flex -->
  <div class="item">B</div>  <!-- item flex -->
  <div class="item">C</div>  <!-- item flex -->
</div>
```

```css
.container {
  display: flex;  /* ATIVA o flexbox! */
}
```

Com apenas `display: flex`, os itens já se colocam lado a lado
(em linha, da esquerda para a direita).

### O Eixo Principal e o Eixo Cruzado

O Flexbox trabalha com dois eixos:
- **Eixo principal** (*main axis*): a direção dos itens
- **Eixo cruzado** (*cross axis*): perpendicular ao principal

```
flex-direction: row (padrão):
→ → → (eixo principal: horizontal)
↓ (eixo cruzado: vertical)

flex-direction: column:
↓ (eixo principal: vertical)
→ → → (eixo cruzado: horizontal)
```

### Propriedades do Container

#### `flex-direction` — Direção dos Itens

```css
.container {
  flex-direction: row;            /* padrão: esquerda → direita */
  flex-direction: row-reverse;    /* direita → esquerda */
  flex-direction: column;         /* cima → baixo */
  flex-direction: column-reverse; /* baixo → cima */
}
```

#### `justify-content` — Alinhamento no Eixo Principal

```css
.container {
  justify-content: flex-start;    /* padrão: no início */
  justify-content: flex-end;      /* no fim */
  justify-content: center;        /* centralizado */
  justify-content: space-between; /* espaço entre os itens (sem nas bordas) */
  justify-content: space-around;  /* espaço em volta de cada item */
  justify-content: space-evenly;  /* espaço igual entre tudo */
}
```

```
space-between: [A]    [B]    [C]
space-around:   [A]  [B]  [C]
space-evenly:  [A]  [B]  [C]
```

#### `align-items` — Alinhamento no Eixo Cruzado

```css
.container {
  height: 200px;                /* precisa ter altura definida */
  align-items: stretch;         /* padrão: estica para preencher */
  align-items: flex-start;      /* alinha no topo */
  align-items: flex-end;        /* alinha embaixo */
  align-items: center;          /* centraliza verticalmente */
  align-items: baseline;        /* alinha pela linha de base do texto */
}
```

#### `flex-wrap` — Quebra de Linha

```css
.container {
  flex-wrap: nowrap;   /* padrão: tudo em uma linha (pode vazar) */
  flex-wrap: wrap;     /* quebra para a próxima linha se não couber */
  flex-wrap: wrap-reverse; /* quebra para cima */
}
```

#### `gap` — Espaço Entre os Itens

```css
.container {
  gap: 16px;           /* espaço igual entre todos os itens */
  gap: 16px 24px;      /* gap de linha, gap de coluna */
  row-gap: 16px;
  column-gap: 24px;
}
```

### Propriedades dos Itens

#### `flex` — Crescimento e Encolhimento

```css
.item {
  flex: 1;       /* cresce para preencher o espaço disponível igualmente */
  flex: 2;       /* cresce o dobro dos itens com flex: 1 */
  flex: 0 0 200px; /* não cresce, não encolhe, começa em 200px */
}
```

#### `align-self` — Alinhamento Individual

```css
/* Sobrescreve o align-items do container para esse item específico */
.item-especial {
  align-self: flex-end;   /* só esse item fica embaixo */
}
```

#### `order` — Ordem Visual

```css
.item-a { order: 2; }   /* aparece segundo */
.item-b { order: 1; }   /* aparece primeiro */
.item-c { order: 3; }   /* aparece terceiro */
/* Padrão é 0 para todos */
```

### Padrões Comuns com Flexbox

#### Centralizar Completamente

```css
/* O jeito mais fácil de centralizar em CSS */
.container {
  display: flex;
  justify-content: center;
  align-items: center;
  height: 100vh;  /* ocupa a tela toda */
}
```

#### Navbar

```css
nav {
  display: flex;
  justify-content: space-between;  /* logo à esquerda, links à direita */
  align-items: center;
  padding: 0 32px;
  height: 64px;
  background: #fff;
}

nav ul {
  display: flex;
  gap: 24px;
  list-style: none;
}
```

#### Grid de Cards

```css
.cards {
  display: flex;
  flex-wrap: wrap;
  gap: 24px;
}

.card {
  flex: 1 1 300px;  /* mínimo 300px, cresce para preencher */
  /* flex-grow: 1, flex-shrink: 1, flex-basis: 300px */
}
```

---

## 5. Display — Como os Elementos se Comportam

A propriedade `display` define o tipo de caixa de um elemento.
Entender isso é fundamental para o layout.

### `block` — Elemento de Bloco

Ocupa **toda a largura disponível** e força uma quebra de linha:

```css
div, p, h1, h2, ul, section, header, footer {
  display: block; /* já são block por padrão */
}
```

```
[   elemento block   ]
[   próximo elemento ]
```

### `inline` — Elemento Inline

Ocupa apenas o **espaço do seu conteúdo**, fica na mesma linha:

```css
span, a, strong, em {
  display: inline; /* já são inline por padrão */
}
```

```
Texto [link] mais texto [outro link] continuando na linha
```

> ⚠️ Elementos `inline` **ignoram** `width`, `height`,
> `margin-top` e `margin-bottom`!

### `inline-block` — O Melhor dos Dois

Fica na mesma linha **E** aceita width, height, margin e padding:

```css
.tag {
  display: inline-block;
  padding: 4px 8px;
  background: #e8f0fe;
  border-radius: 4px;
}
```

### `none` — Esconde o Elemento

```css
.oculto {
  display: none; /* remove completamente do layout (não ocupa espaço) */
}

/* Diferente de visibility: hidden (esconde mas mantém o espaço) */
.invisivel {
  visibility: hidden;
}
```

---

## 6. Position — Posicionamento Avançado

A propriedade `position` muda como o elemento se posiciona na página.
Junto com `top`, `right`, `bottom` e `left`, você tem controle total.

### `static` — Padrão

Todos os elementos são `static` por padrão. Seguem o **fluxo normal**
do documento (um após o outro). As propriedades top/right/bottom/left
não têm efeito em elementos `static`.

### `relative` — Relativo à Posição Original

O elemento é deslocado **relativo à sua posição normal**, mas ainda
**ocupa o espaço original** no layout:

```css
.deslocado {
  position: relative;
  top: 10px;   /* desce 10px da posição original */
  left: 20px;  /* desloca 20px para a direita */
}
```

> 💡 Muito usado como "âncora" para filhos com `position: absolute`!

### `absolute` — Relativo ao Pai Posicionado

O elemento é **retirado do fluxo** (não ocupa espaço) e posicionado
relativo ao **ancestral mais próximo com position ≠ static**:

```css
.container {
  position: relative;  /* âncora para o filho absolute */
  width: 300px;
  height: 200px;
}

.badge {
  position: absolute;
  top: -8px;
  right: -8px;
  /* fica no canto superior direito do .container */
}
```

### `fixed` — Relativo à Viewport

O elemento **fica fixo na tela** mesmo durante o scroll:

```css
/* Navbar que fica sempre visível no topo */
header {
  position: fixed;
  top: 0;
  left: 0;
  width: 100%;
  z-index: 100;  /* fica na frente de outros elementos */
}

/* Botão "voltar ao topo" */
.botao-topo {
  position: fixed;
  bottom: 24px;
  right: 24px;
}
```

### `sticky` — Grudento

Comporta-se como `relative` até um ponto do scroll, depois "gruda":

```css
/* O cabeçalho da tabela gruda ao fazer scroll */
thead th {
  position: sticky;
  top: 0;
  background: white;
  z-index: 1;
}
```

### `z-index` — Profundidade

Controla qual elemento fica na frente quando há sobreposição.
Funciona apenas em elementos posicionados (position ≠ static):

```css
.fundo    { z-index: 1; }
.meio     { z-index: 2; }
.frente   { z-index: 3; }   /* este fica na frente de todos */
.modal    { z-index: 1000; } /* modais geralmente têm z-index alto */
```

---

## 7. Pseudo-classes — Estilos Condicionais

Pseudo-classes aplicam estilos com base no **estado** ou **posição**
de um elemento. São indicadas com `:` antes do nome:

### Interação do Usuário

```css
/* Quando o cursor está sobre o elemento */
a:hover {
  color: #1a73e8;
  text-decoration: underline;
}

button:hover {
  background-color: #0d5bba;
}

/* Quando o elemento está sendo clicado */
button:active {
  transform: scale(0.98);
}

/* Quando o elemento tem foco (teclado/clique) */
input:focus {
  border-color: #1a73e8;
  outline: none;
}

a:focus {
  outline: 2px solid #1a73e8;
  outline-offset: 2px;
}

/* Quando o campo foi visitado */
a:visited {
  color: purple;
}
```

### Seleção por Posição

```css
/* Primeiro filho */
li:first-child {
  font-weight: bold;
}

/* Último filho */
li:last-child {
  border-bottom: none;
}

/* Enésimo filho */
tr:nth-child(even)  { background: #f5f5f5; }  /* linhas pares */
tr:nth-child(odd)   { background: white; }     /* linhas ímpares */
tr:nth-child(3)     { color: red; }            /* exatamente a 3ª */
li:nth-child(3n)    { color: blue; }           /* a cada 3 elementos */

/* Apenas filho (não tem irmãos) */
p:only-child {
  font-size: 1.2rem;
}
```

### Estado de Formulários

```css
input:required   { border-left: 3px solid #e53935; }
input:optional   { border-left: 3px solid #ccc; }
input:valid      { border-color: #43a047; }
input:invalid    { border-color: #e53935; }
input:disabled   { background: #f5f5f5; color: #999; cursor: not-allowed; }
input:checked    { accent-color: #1a73e8; }

/* Placeholder */
input::placeholder {
  color: #999;
  font-style: italic;
}
```

### `:not()` — Negação

```css
/* Seleciona todos os parágrafos EXCETO os com classe .especial */
p:not(.especial) {
  color: #555;
}

/* Botões que NÃO são de submit */
button:not([type="submit"]) {
  background: transparent;
}
```

---

## 8. Pseudo-elementos

Pseudo-elementos criam "elementos virtuais" que não existem no HTML.
São indicados com `::` (dois pontos duplos):

### `::before` e `::after`

Inserem conteúdo **antes** ou **depois** do conteúdo real do elemento.
Precisam obrigatoriamente da propriedade `content`:

```css
/* Adiciona uma seta antes de todos os links de um menu */
nav a::before {
  content: "→ ";
}

/* Adiciona um asterisco vermelho após labels obrigatórios */
label.required::after {
  content: " *";
  color: red;
}

/* Separador entre itens de menu (exceto o último) */
nav li:not(:last-child)::after {
  content: "|";
  margin: 0 8px;
  color: #ccc;
}
```

### Usos Avançados de `::before` e `::after`

```css
/* Card com linha decorativa à esquerda */
.card::before {
  content: "";           /* content vazio — só visual */
  display: block;
  width: 4px;
  height: 100%;
  background: #1a73e8;
  position: absolute;
  left: 0;
  top: 0;
  border-radius: 4px 0 0 4px;
}

.card {
  position: relative;   /* necessário para o ::before absolute funcionar */
}
```

### `::first-letter` e `::first-line`

```css
/* Primeira letra do parágrafo maior (efeito de capitular) */
p::first-letter {
  font-size: 3rem;
  font-weight: bold;
  float: left;
  line-height: 1;
  margin-right: 4px;
}

/* Primeira linha do parágrafo em maiúsculo */
p::first-line {
  font-variant: small-caps;
}
```

### `::selection`

```css
/* Estilo do texto quando selecionado com o mouse */
::selection {
  background-color: #1a73e8;
  color: white;
}
```

---

## 9. Variáveis CSS (Custom Properties)

Variáveis CSS permitem que você defina valores **uma vez** e
**reutilize em todo o CSS**. Se precisar mudar a cor primária
do site, muda em um único lugar:

```css
/* Definindo variáveis na raiz (disponível em toda a página) */
:root {
  /* Cores */
  --cor-primaria: #1a73e8;
  --cor-primaria-escura: #1557b0;
  --cor-texto: #333333;
  --cor-texto-suave: #666666;
  --cor-fundo: #ffffff;
  --cor-fundo-alt: #f5f5f5;

  /* Tipografia */
  --fonte-principal: "Roboto", Arial, sans-serif;
  --tamanho-base: 16px;

  /* Espaçamento */
  --espaco-pequeno: 8px;
  --espaco-medio: 16px;
  --espaco-grande: 32px;

  /* Bordas */
  --raio-borda: 8px;
  --sombra-card: 0 2px 8px rgba(0, 0, 0, 0.1);
}

/* Usando as variáveis com var() */
body {
  font-family: var(--fonte-principal);
  color: var(--cor-texto);
  background: var(--cor-fundo);
}

.btn {
  background: var(--cor-primaria);
  padding: var(--espaco-pequeno) var(--espaco-medio);
  border-radius: var(--raio-borda);
}

.btn:hover {
  background: var(--cor-primaria-escura);
}

.card {
  background: var(--cor-fundo);
  padding: var(--espaco-grande);
  border-radius: var(--raio-borda);
  box-shadow: var(--sombra-card);
}
```

### Variáveis em Componentes Específicos

```css
/* Sobrescrevendo uma variável localmente */
.tema-escuro {
  --cor-fundo: #1a1a2e;
  --cor-texto: #e0e0e0;
}

/* Dentro de .tema-escuro, as variáveis sobrescritas serão usadas */
```

---

## 10. Transições e Animações Básicas

### `transition` — Mudanças Suaves

A propriedade `transition` faz com que mudanças de estilo aconteçam
**gradualmente** em vez de instantaneamente:

```css
/* Sintaxe: transition: propriedade duração timing-function delay; */

.btn {
  background-color: #1a73e8;
  transition: background-color 0.3s ease;
}

.btn:hover {
  background-color: #1557b0;
  /* ao passar o mouse, a mudança leva 0.3s */
}

/* Múltiplas propriedades */
.card {
  transform: translateY(0);
  box-shadow: 0 2px 8px rgba(0,0,0,0.1);
  transition: transform 0.3s ease, box-shadow 0.3s ease;
}

.card:hover {
  transform: translateY(-4px);
  box-shadow: 0 8px 24px rgba(0,0,0,0.15);
  /* efeito de "levantar" o card */
}

/* Transição em TUDO (use com moderação) */
.elemento {
  transition: all 0.3s ease;
}
```

### Funções de Timing

```css
transition: color 0.3s linear;      /* velocidade constante */
transition: color 0.3s ease;        /* começa rápido, termina devagar (padrão) */
transition: color 0.3s ease-in;     /* começa devagar */
transition: color 0.3s ease-out;    /* termina devagar */
transition: color 0.3s ease-in-out; /* começa e termina devagar */
```

### `transform` — Transformações Visuais

Transforma o elemento sem afetar o layout dos outros elementos:

```css
.elemento {
  /* Escalar */
  transform: scale(1.1);       /* 10% maior */
  transform: scaleX(0.5);      /* metade da largura */

  /* Mover */
  transform: translateX(20px); /* 20px para a direita */
  transform: translateY(-10px);/* 10px para cima */

  /* Rotacionar */
  transform: rotate(45deg);    /* 45 graus no sentido horário */
  transform: rotate(-90deg);   /* 90 graus no sentido anti-horário */

  /* Inclinar */
  transform: skewX(10deg);

  /* Múltiplas (da direita para a esquerda) */
  transform: translateY(-4px) scale(1.02);
}
```

---

## 🔑 Resumo dos Conceitos-Chave

| Conceito | Por que é importante |
|----------|---------------------|
| HTML Semântico | SEO, acessibilidade, código legível |
| Formulários | Entrada de dados do usuário |
| Flexbox | Layout moderno de 1 dimensão |
| `display` | Controla o comportamento de bloco vs inline |
| `position` | Posicionamento absoluto/fixo/sticky |
| Pseudo-classes | Estilos baseados em estado e posição |
| Variáveis CSS | Manutenibilidade e consistência visual |
| Transitions | Interações suaves e polidas |

---

## ➡️ Próximo Passo

Com essas ferramentas você já consegue construir sites bem estruturados
e visualmente atrativos. No nível avançado, você aprenderá **CSS Grid**,
**responsividade com media queries**, **animações com @keyframes** e
boas práticas de **acessibilidade** e **SEO**.
