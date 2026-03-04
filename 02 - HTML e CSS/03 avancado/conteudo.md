# 🌐 HTML e CSS — Nível Avançado

> **Pré-requisito:** Você já domina HTML semântico, formulários,
> Flexbox, position, pseudo-classes, variáveis CSS e transições.
>
> Neste nível você aprenderá as ferramentas que separam sites
> "funcionais" de sites **profissionais**: CSS Grid para layouts
> complexos, media queries para responsividade, animações poderosas,
> acessibilidade real e otimização de performance.

---

## 📌 Índice

1. [CSS Grid — Layout Bidimensional](#1-css-grid--layout-bidimensional)
2. [Responsividade — Media Queries](#2-responsividade--media-queries)
3. [Unidades Relativas — rem, em, vw, vh, %](#3-unidades-relativas--rem-em-vw-vh-)
4. [Funções CSS — clamp(), min(), max(), calc()](#4-funções-css--clamp-min-max-calc)
5. [Animações com @keyframes](#5-animações-com-keyframes)
6. [Acessibilidade (a11y)](#6-acessibilidade-a11y)
7. [SEO e Meta Tags](#7-seo-e-meta-tags)
8. [Performance no Front-end](#8-performance-no-front-end)
9. [Dark Mode com CSS](#9-dark-mode-com-css)
10. [Boas Práticas e Organização de CSS](#10-boas-práticas-e-organização-de-css)

---

## 1. CSS Grid — Layout Bidimensional

Flexbox é ótimo para **uma dimensão** (linha OU coluna).
CSS Grid é para **duas dimensões** (linhas E colunas ao mesmo tempo).

Pense assim:
- **Flexbox** = organizar itens em uma prateleira (1D)
- **Grid** = organizar itens em uma grelha de tijolo (2D)

### Ativando o Grid

```css
.container {
  display: grid;
}
```

### `grid-template-columns` e `grid-template-rows`

Define quantas colunas e linhas o grid vai ter:

```css
.container {
  display: grid;

  /* 3 colunas de tamanhos iguais */
  grid-template-columns: 200px 200px 200px;

  /* Forma abreviada com repeat() */
  grid-template-columns: repeat(3, 200px);

  /* Colunas com tamanhos diferentes */
  grid-template-columns: 250px 1fr 1fr;
  /* 250px fixos + resto dividido em 2 partes iguais */

  /* Linhas */
  grid-template-rows: 80px 1fr 60px;
  /* header de 80px + conteúdo flexível + footer de 60px */
}
```

### A Unidade `fr` (Fraction — Fração)

`fr` é exclusiva do Grid. Representa uma **fração do espaço disponível**:

```css
grid-template-columns: 1fr 2fr 1fr;
/*
  Espaço total = 4 partes
  Col 1 = 1/4 do espaço
  Col 2 = 2/4 (metade)
  Col 3 = 1/4 do espaço
*/

grid-template-columns: repeat(4, 1fr);
/* 4 colunas com exatamente o mesmo tamanho */
```

### `gap` — Espaço Entre Células

```css
.container {
  gap: 16px;           /* entre linhas E colunas */
  row-gap: 16px;
  column-gap: 24px;
}
```

### `grid-template-areas` — Nomeando Áreas

A forma mais visual e legível de criar layouts complexos:

```html
<div class="pagina">
  <header class="header">Header</header>
  <nav class="sidebar">Sidebar</nav>
  <main class="conteudo">Conteúdo</main>
  <footer class="footer">Footer</footer>
</div>
```

```css
.pagina {
  display: grid;
  grid-template-areas:
    "header  header"
    "sidebar conteudo"
    "footer  footer";
  grid-template-columns: 250px 1fr;
  grid-template-rows: 64px 1fr 48px;
  min-height: 100vh;
  gap: 0;
}

/* Cada elemento vai para sua área nomeada */
.header   { grid-area: header; }
.sidebar  { grid-area: sidebar; }
.conteudo { grid-area: conteudo; }
.footer   { grid-area: footer; }
```

O mapa de areas no CSS é como um **desenho do layout**. Use `.`
para células vazias:

```css
grid-template-areas:
  "logo  nav   nav  nav"
  "hero  hero  hero hero"
  ".     card1 card2 .";
```

### Posicionando Itens no Grid

```css
.item {
  /* Por número de linha de grid */
  grid-column: 1 / 3;  /* da linha 1 até a linha 3 (ocupa 2 colunas) */
  grid-row: 1 / 2;     /* da linha 1 até a linha 2 (ocupa 1 linha) */

  /* Usando span (quantidade de células) */
  grid-column: 1 / span 2;   /* começa na coluna 1, ocupa 2 colunas */
  grid-row: 2 / span 3;      /* começa na linha 2, ocupa 3 linhas */
}
```

### Grid Responsivo com `auto-fill` e `minmax()`

O recurso mais poderoso do Grid — cria layouts responsivos
**sem media queries**:

```css
.cards {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
  gap: 24px;
}
/*
  auto-fill: cria tantas colunas quanto couberem
  minmax(280px, 1fr): cada coluna tem mínimo 280px, máximo 1fr
  → Em uma tela larga: 4 colunas
  → Em uma tela média: 2 colunas
  → No celular: 1 coluna
  Tudo automático!
*/
```

### Alinhamento no Grid

```css
.container {
  /* Alinha TODOS os itens dentro das células */
  justify-items: start | end | center | stretch;  /* horizontal */
  align-items: start | end | center | stretch;    /* vertical */

  /* Alinha o grid todo dentro do container */
  justify-content: start | end | center | space-between;
  align-content: start | end | center | space-between;
}

/* Alinha um item específico dentro da sua célula */
.item {
  justify-self: center;
  align-self: end;
  place-self: center center; /* shorthand: align justify */
}
```

---

## 2. Responsividade — Media Queries

Um site responsivo **adapta seu layout** para funcionar bem em
qualquer tamanho de tela: celular, tablet, desktop, TV.

### A Meta Tag Viewport (Obrigatória!)

Você já sabe que essa tag vai no `<head>`. Ela instrui o celular
a NÃO fazer zoom e a usar a largura real da tela:

```html
<meta name="viewport" content="width=device-width, initial-scale=1.0">
```

Sem isso, o celular renderiza a página como se tivesse 980px de largura
e depois faz zoom para caber, tornando o texto minúsculo.

### Media Queries — A Sintaxe

```css
/* Estilos gerais (mobile first!) */
.container {
  width: 100%;
  padding: 16px;
}

/* A partir de 600px (tablet) */
@media (min-width: 600px) {
  .container {
    padding: 24px;
  }
}

/* A partir de 900px (desktop) */
@media (min-width: 900px) {
  .container {
    max-width: 1200px;
    margin: 0 auto;
    padding: 32px;
  }
}
```

### Mobile First — A Abordagem Correta

**Mobile First** significa: escreva os estilos para celular primeiro,
depois adicione `@media (min-width: ...)` para telas maiores.

```css
/* ✅ Mobile First (recomendado) */
.nav {
  display: flex;
  flex-direction: column;  /* menu vertical no celular */
}

@media (min-width: 768px) {
  .nav {
    flex-direction: row;   /* menu horizontal no tablet/desktop */
  }
}

/* ❌ Desktop First (evite) */
.nav {
  flex-direction: row;
}

@media (max-width: 767px) {
  .nav {
    flex-direction: column;
  }
}
```

Por quê Mobile First? Celulares têm as maiores limitações
(tela, banda, CPU). Começar pelo mais limitado garante que o
essencial funcione em tudo.

### Breakpoints Comuns

```css
/* Referência padrão (adapte conforme necessário) */
/* Mobile: < 600px        (sem media query — estilos base) */
/* Tablet: 600px - 899px  @media (min-width: 600px) */
/* Desktop: 900px+        @media (min-width: 900px) */
/* Wide: 1200px+          @media (min-width: 1200px) */
```

### Outros Tipos de Media Query

```css
/* Orientação do dispositivo */
@media (orientation: landscape) { /* modo paisagem */ }
@media (orientation: portrait)  { /* modo retrato */ }

/* Preferência de esquema de cores do sistema */
@media (prefers-color-scheme: dark)  { /* modo escuro */ }
@media (prefers-color-scheme: light) { /* modo claro */ }

/* Reduzir movimento (para usuários sensíveis a animações) */
@media (prefers-reduced-motion: reduce) {
  * {
    animation-duration: 0.01ms !important;
    transition-duration: 0.01ms !important;
  }
}

/* Impressão */
@media print {
  nav, footer, .anuncio { display: none; }
  body { font-size: 12pt; color: black; }
}
```

---

## 3. Unidades Relativas — rem, em, vw, vh, %

Você já conhece `px` (pixels absolutos). Mas no design responsivo,
unidades relativas são muito mais poderosas:

### `rem` — Relativo ao Root

`1rem` = tamanho da fonte do elemento `<html>` (geralmente 16px).
**Use para tamanhos de fonte e espaçamentos principais:**

```css
html { font-size: 16px; }

h1 { font-size: 2.5rem; }  /* 40px */
h2 { font-size: 1.75rem; } /* 28px */
p  { font-size: 1rem; }    /* 16px */

/* A vantagem: se o usuário aumenta o tamanho de fonte
   no browser, tudo escala proporcionalmente */
```

### `em` — Relativo ao Elemento Pai

`1em` = tamanho da fonte do **elemento pai**.
**Use para padding/margin em componentes (escala junto com a fonte):**

```css
.btn {
  font-size: 1rem;    /* 16px */
  padding: 0.75em 1.5em;
  /* padding = 0.75 × 16px = 12px  e  1.5 × 16px = 24px */
}

.btn.grande {
  font-size: 1.25rem;  /* 20px */
  /* padding se torna: 15px e 30px — escala automaticamente! */
}
```

### `vw` e `vh` — Relativo à Viewport

- `1vw` = 1% da **largura** da viewport
- `1vh` = 1% da **altura** da viewport

```css
/* Seção que ocupa a tela toda */
.hero {
  width: 100vw;
  height: 100vh;
}

/* Título responsivo que nunca fica grande demais */
h1 {
  font-size: 5vw;  /* 5% da largura da tela */
}
```

### `%` — Relativo ao Pai

```css
.container { width: 100%; }         /* 100% do pai */
.coluna    { width: 50%; }          /* metade do pai */
img        { max-width: 100%; }     /* nunca maior que o container */
```

---

## 4. Funções CSS — clamp(), min(), max(), calc()

### `calc()` — Cálculos Mistos

Permite combinar diferentes unidades numa expressão matemática:

```css
.sidebar {
  width: calc(300px + 5%);
}

.conteudo {
  width: calc(100% - 300px - 32px); /* total - sidebar - gap */
}

.espaco {
  padding: calc(var(--espaco-base) * 2);
}
```

### `clamp(mínimo, ideal, máximo)` — Valores Fluidos

O mais poderoso para tipografia responsiva.
O valor "ideal" é aplicado, mas nunca menor que "mínimo" nem maior que "máximo":

```css
h1 {
  /* Nunca menor que 24px, nunca maior que 56px,
     idealmente 5% da largura da viewport */
  font-size: clamp(24px, 5vw, 56px);
}

.container {
  /* Entre 16px e 64px, idealmente 5vw */
  padding: clamp(16px, 5vw, 64px);
}
```

### `min()` e `max()`

```css
.card {
  /* Largura = menor valor entre 400px e 100% */
  /* No celular: 100%. No desktop: máximo 400px */
  width: min(400px, 100%);
}

.texto {
  /* Tamanho = maior valor entre 16px e 2vw */
  /* Nunca menor que 16px mesmo em telas pequenas */
  font-size: max(16px, 2vw);
}
```

---

## 5. Animações com @keyframes

Enquanto `transition` anima entre **dois estados** (normal → hover),
`@keyframes` permite criar **animações com múltiplos estados**,
que podem rodar automaticamente:

### Sintaxe de @keyframes

```css
/* Definindo a animação (pode ser em qualquer lugar do CSS) */
@keyframes nome-da-animacao {
  from {
    /* estado inicial */
    opacity: 0;
    transform: translateY(20px);
  }
  to {
    /* estado final */
    opacity: 1;
    transform: translateY(0);
  }
}

/* Com múltiplos passos usando porcentagens */
@keyframes pulsar {
  0%   { transform: scale(1); }
  50%  { transform: scale(1.1); }
  100% { transform: scale(1); }
}

@keyframes slideIn {
  0%   { transform: translateX(-100%); opacity: 0; }
  60%  { transform: translateX(10px); opacity: 1; }
  100% { transform: translateX(0); }
}
```

### Aplicando a Animação

```css
.elemento {
  animation-name: nome-da-animacao;    /* qual animação */
  animation-duration: 1s;              /* quanto tempo */
  animation-timing-function: ease-out; /* ritmo */
  animation-delay: 0.3s;              /* atraso antes de começar */
  animation-iteration-count: 3;        /* quantas vezes (infinite = infinito) */
  animation-direction: alternate;      /* alternate = vai e volta */
  animation-fill-mode: forwards;       /* mantém o estado final após acabar */

  /* Shorthand */
  animation: nome-da-animacao 1s ease-out 0.3s forwards;
}

/* Animação contínua de carregamento */
.spinner {
  animation: girar 1s linear infinite;
}

@keyframes girar {
  from { transform: rotate(0deg); }
  to   { transform: rotate(360deg); }
}
```

### Animações de Entrada Encadeadas

```css
.card {
  opacity: 0;
  animation: aparecer 0.6s ease forwards;
}

/* Cada card aparece 0.1s depois do anterior */
.card:nth-child(1) { animation-delay: 0.0s; }
.card:nth-child(2) { animation-delay: 0.1s; }
.card:nth-child(3) { animation-delay: 0.2s; }
.card:nth-child(4) { animation-delay: 0.3s; }

@keyframes aparecer {
  from {
    opacity: 0;
    transform: translateY(24px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}
```

---

## 6. Acessibilidade (a11y)

*a11y* é a abreviação de *accessibility* (11 letras entre o 'a' e o 'y').
Um site acessível funciona para **todos os usuários**, incluindo
pessoas com deficiência visual, auditiva, motora ou cognitiva.

### Por Que Isso Importa

- ~15% da população mundial tem algum tipo de deficiência
- Leitores de tela (como NVDA, JAWS, VoiceOver) usam a semântica
  HTML para narrar o conteúdo da página
- Acessibilidade melhora a experiência de **todos** os usuários
- É um requisito legal em muitos países

### Semântica é a Base

Tags semânticas corretas já resolvem 80% da acessibilidade:

```html
<!-- ❌ Ruim para acessibilidade -->
<div onclick="...">Clique aqui</div>
<div class="titulo">Meu Artigo</div>

<!-- ✅ Correto -->
<button onclick="...">Clique aqui</button>
<h2>Meu Artigo</h2>
```

### Atributos ARIA

ARIA (*Accessible Rich Internet Applications*) fornece informações
adicionais para tecnologias assistivas quando o HTML puro não é suficiente:

```html
<!-- aria-label: nome acessível quando não há texto visível -->
<button aria-label="Fechar modal">
  <svg><!-- ícone X --></svg>
</button>

<!-- aria-hidden: esconde do leitor de tela (decorativo) -->
<span aria-hidden="true">★★★★☆</span>
<span class="sr-only">Avaliação: 4 de 5 estrelas</span>

<!-- aria-expanded: indica se um dropdown está aberto -->
<button aria-expanded="false" aria-controls="menu-dropdown">
  Menu
</button>
<ul id="menu-dropdown" hidden>...</ul>

<!-- role: define o papel semântico quando a tag não é adequada -->
<div role="alert">Formulário enviado com sucesso!</div>
<div role="navigation" aria-label="Menu principal">...</div>

<!-- aria-describedby: associa uma descrição adicional -->
<input type="password" id="senha" aria-describedby="dica-senha">
<p id="dica-senha">A senha deve ter no mínimo 8 caracteres.</p>

<!-- aria-live: anuncia mudanças dinâmicas no conteúdo -->
<div aria-live="polite" id="resultado-busca">
  <!-- conteúdo que muda dinamicamente -->
</div>
```

### Classe `sr-only` — Visível Apenas para Leitores de Tela

Um padrão muito útil: texto que o leitor de tela fala mas que
não aparece visualmente:

```css
.sr-only {
  position: absolute;
  width: 1px;
  height: 1px;
  padding: 0;
  margin: -1px;
  overflow: hidden;
  clip: rect(0, 0, 0, 0);
  white-space: nowrap;
  border: 0;
}
```

```html
<!-- Ícone com significado: o leitor de tela vai ler "Fechar" -->
<button>
  <span aria-hidden="true">✕</span>
  <span class="sr-only">Fechar</span>
</button>
```

### Contraste de Cores

O WCAG (padrão internacional) exige:
- **4.5:1** para texto normal (mínimo AA)
- **3:1** para textos grandes (18px+) e elementos UI (mínimo AA)
- **7:1** para texto normal (nível AAA)

```css
/* ❌ Contraste insuficiente */
p { color: #aaaaaa; background: #ffffff; } /* 2.3:1 */

/* ✅ Contraste adequado */
p { color: #595959; background: #ffffff; } /* 7:0:1 */
p { color: #333333; background: #ffffff; } /* 12.6:1 */
```

> 💡 Use [https://webaim.org/resources/contrastchecker/](https://webaim.org/resources/contrastchecker/)
> para verificar o contraste das suas cores.

### Navegação por Teclado

Todos os elementos interativos devem ser alcançáveis via `Tab`:

```css
/* Nunca remova o outline sem substituir! */

/* ❌ Péssimo para acessibilidade */
* { outline: none; }

/* ✅ Substituindo por um estilo melhor */
:focus-visible {
  outline: 2px solid #1a73e8;
  outline-offset: 3px;
  border-radius: 3px;
}
```

---

## 7. SEO e Meta Tags

SEO (*Search Engine Optimization*) é um conjunto de práticas para
fazer sua página aparecer melhor nos resultados do Google.

### Meta Tags Essenciais

```html
<head>
  <!-- Título da página (30-60 caracteres) — aparece nos resultados do Google -->
  <title>Aprenda HTML e CSS do Zero | Meu Blog</title>

  <!-- Descrição (150-160 caracteres) — aparece abaixo do título no Google -->
  <meta name="description" content="Guia completo para aprender HTML e CSS do zero ao avançado, com exemplos práticos e exercícios.">

  <!-- Impede que robôs indexem uma página específica -->
  <meta name="robots" content="noindex, nofollow">

  <!-- Autor -->
  <meta name="author" content="Luiz">

  <!-- Canonical: evita conteúdo duplicado -->
  <link rel="canonical" href="https://meusite.com/pagina">
</head>
```

### Open Graph — Compartilhamento em Redes Sociais

Controla como a página aparece quando alguém compartilha no
Facebook, WhatsApp, LinkedIn, Twitter:

```html
<!-- Open Graph (Facebook, WhatsApp, LinkedIn...) -->
<meta property="og:type"        content="website">
<meta property="og:title"       content="Aprenda HTML e CSS do Zero">
<meta property="og:description" content="Guia completo com exemplos práticos.">
<meta property="og:image"       content="https://meusite.com/og-image.jpg">
<meta property="og:url"         content="https://meusite.com/html-css">
<meta property="og:locale"      content="pt_BR">

<!-- Twitter Cards -->
<meta name="twitter:card"        content="summary_large_image">
<meta name="twitter:title"       content="Aprenda HTML e CSS do Zero">
<meta name="twitter:description" content="Guia completo com exemplos práticos.">
<meta name="twitter:image"       content="https://meusite.com/og-image.jpg">
```

### Favicon — Ícone da Aba

```html
<!-- Favicon simples -->
<link rel="icon" href="favicon.ico">

<!-- Favicon moderno (suporta PNG, SVG) -->
<link rel="icon" type="image/png" sizes="32x32" href="favicon-32x32.png">
<link rel="icon" type="image/svg+xml" href="favicon.svg">

<!-- Ícone para iOS (quando o usuário salva na tela inicial) -->
<link rel="apple-touch-icon" href="apple-touch-icon.png">
```

### HTML Semântico e SEO

Buscadores entendem a hierarquia do conteúdo via HTML semântico:

```html
<!-- Google dá mais peso ao conteúdo em tags semânticas corretas -->
<article>
  <h1>Título Principal (mais importante para SEO)</h1>
  <p>Introdução com <strong>palavras-chave importantes</strong>.</p>

  <h2>Subtítulo de Seção</h2>
  <p>Conteúdo relevante...</p>

  <!-- Imagens com alt text são indexadas pelo Google Imagens -->
  <img src="foto.jpg" alt="Descrição precisa do conteúdo da imagem">
</article>
```

---

## 8. Performance no Front-end

Um site rápido tem melhores rankings no Google, menores taxas de
abandono e melhor experiência para todos (especialmente em conexões lentas).

### Lazy Loading de Imagens

Imagens fora da viewport só são carregadas quando o usuário
está prestes a vê-las:

```html
<!-- loading="lazy" — nativo do HTML5, sem JavaScript! -->
<img src="foto.jpg" alt="Foto" loading="lazy" width="800" height="600">

<!-- Para imagens acima da dobra (visíveis sem scroll): eager (padrão) -->
<img src="hero.jpg" alt="Hero" loading="eager">
```

> 💡 **Sempre especifique `width` e `height`** nas imagens.
> Isso evita o Layout Shift (o conteúdo "pulando" enquanto a imagem carrega),
> que prejudica a experiência e o score do Google Lighthouse.

### Atributo `srcset` — Imagens Responsivas

Fornece versões diferentes da imagem para diferentes tamanhos de tela:

```html
<img
  src="foto-800.jpg"
  srcset="
    foto-400.jpg  400w,
    foto-800.jpg  800w,
    foto-1200.jpg 1200w
  "
  sizes="
    (max-width: 600px) 100vw,
    (max-width: 900px) 50vw,
    800px
  "
  alt="Descrição"
  loading="lazy"
>
```

### Formatos de Imagem Modernos

```html
<!-- WebP: ~30% menor que JPEG/PNG com a mesma qualidade -->
<picture>
  <source srcset="foto.webp" type="image/webp">
  <source srcset="foto.avif" type="image/avif">
  <!-- Fallback para browsers antigos -->
  <img src="foto.jpg" alt="Foto" loading="lazy">
</picture>
```

### Carregamento Eficiente de Fontes

```html
<!-- preconnect: estabelece conexão antecipada com o servidor de fontes -->
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Roboto&display=swap" rel="stylesheet">
```

```css
/* font-display: swap — mostra texto no fallback enquanto a fonte carrega */
@font-face {
  font-family: "MinhaFonte";
  src: url("minha-fonte.woff2") format("woff2");
  font-display: swap;
}
```

### Atributos `defer` e `async` para Scripts

```html
<!-- Bloqueia o HTML enquanto carrega e executa — ❌ NUNCA use assim -->
<script src="script.js"></script>

<!-- defer: carrega em paralelo, executa após o HTML — ✅ padrão recomendado -->
<script defer src="script.js"></script>

<!-- async: carrega em paralelo, executa assim que carrega (ordem não garantida) -->
<script async src="analytics.js"></script>
```

---

## 9. Dark Mode com CSS

Implementar dark mode de forma profissional usando CSS variables
e a media query `prefers-color-scheme`:

```css
/* Tema claro (padrão) */
:root {
  --bg: #ffffff;
  --bg-card: #f5f5f5;
  --texto: #1a1a1a;
  --texto-suave: #555555;
  --borda: #e0e0e0;
  --sombra: rgba(0, 0, 0, 0.1);
}

/* Tema escuro — ativado automaticamente pelo sistema */
@media (prefers-color-scheme: dark) {
  :root {
    --bg: #121212;
    --bg-card: #1e1e1e;
    --texto: #e0e0e0;
    --texto-suave: #9e9e9e;
    --borda: #333333;
    --sombra: rgba(0, 0, 0, 0.4);
  }
}

/* Tema escuro manual (via atributo no HTML — para toggle com JS) */
[data-theme="dark"] {
  --bg: #121212;
  --bg-card: #1e1e1e;
  --texto: #e0e0e0;
  --texto-suave: #9e9e9e;
  --borda: #333333;
  --sombra: rgba(0, 0, 0, 0.4);
}

/* Tudo que usa as variáveis muda automaticamente! */
body {
  background-color: var(--bg);
  color: var(--texto);
}

.card {
  background: var(--bg-card);
  border: 1px solid var(--borda);
  box-shadow: 0 2px 8px var(--sombra);
}
```

```html
<!-- Toggle com um atributo no elemento raiz -->
<html data-theme="dark">
```

---

## 10. Boas Práticas e Organização de CSS

### Nomenclatura BEM (Block, Element, Modifier)

BEM é uma convenção de nomenclatura de classes que torna o CSS
mais previsível e organizado:

```
.bloco {}              /* componente pai */
.bloco__elemento {}    /* filho do bloco (dois underscores) */
.bloco--modificador {} /* variação do bloco (dois hifens) */
.bloco__elemento--modificador {}
```

```html
<nav class="nav">
  <ul class="nav__lista">
    <li class="nav__item">
      <a class="nav__link nav__link--ativo" href="/">Início</a>
    </li>
    <li class="nav__item">
      <a class="nav__link" href="/sobre">Sobre</a>
    </li>
  </ul>
</nav>

<button class="btn">Normal</button>
<button class="btn btn--primario">Primário</button>
<button class="btn btn--primario btn--grande">Grande</button>
```

```css
.nav { background: #333; }
.nav__lista { display: flex; list-style: none; gap: 16px; }
.nav__link { color: white; text-decoration: none; }
.nav__link--ativo { border-bottom: 2px solid #1a73e8; }

.btn { padding: 8px 16px; border: none; cursor: pointer; }
.btn--primario { background: #1a73e8; color: white; }
.btn--grande { padding: 12px 24px; font-size: 1.1rem; }
```

### Reset / Normalize

Browsers têm estilos padrão diferentes. Use um reset para partir
de uma base consistente:

```css
/* Reset minimalista e moderno */
*, *::before, *::after {
  box-sizing: border-box;
  margin: 0;
  padding: 0;
}

html {
  font-size: 16px;
  scroll-behavior: smooth;
}

body {
  line-height: 1.5;
  -webkit-font-smoothing: antialiased;
}

img, video, svg {
  display: block;
  max-width: 100%;
}

input, button, textarea, select {
  font: inherit;  /* herda a fonte do body */
}

p, h1, h2, h3, h4, h5, h6 {
  overflow-wrap: break-word;
}
```

### Ordem Recomendada das Declarações CSS

Organizar as propriedades de forma consistente melhora a legibilidade:

```css
.elemento {
  /* 1. Posicionamento */
  position: relative;
  top: 0;
  left: 0;
  z-index: 1;

  /* 2. Display e modelo de caixa */
  display: flex;
  flex-direction: column;
  width: 300px;
  height: 200px;
  margin: 0 auto;
  padding: 16px;

  /* 3. Tipografia */
  font-family: "Roboto", sans-serif;
  font-size: 1rem;
  font-weight: 400;
  line-height: 1.5;
  color: #333;
  text-align: left;

  /* 4. Visual */
  background-color: #fff;
  border: 1px solid #ddd;
  border-radius: 8px;
  box-shadow: 0 2px 8px rgba(0,0,0,0.1);

  /* 5. Transições e animações */
  transition: transform 0.3s ease;
}
```

---

## 🔑 Resumo do Nível Avançado

| Ferramenta | Quando usar |
|------------|-------------|
| CSS Grid | Layouts bidimensionais complexos (página inteira, dashboards) |
| Flexbox | Componentes em 1D (nav, cards em linha, form) |
| Media Queries | Adaptar o layout para diferentes tamanhos de tela |
| `clamp()` | Tipografia e espaçamento fluidos sem media queries |
| `@keyframes` | Animações com múltiplos estados |
| ARIA | Quando o HTML semântico não é suficiente para acessibilidade |
| Open Graph | Controle de aparência em compartilhamentos sociais |
| `loading="lazy"` | Performance em páginas com muitas imagens |
| BEM | Organização e nomenclatura de classes CSS |

---

## 🏁 Parabéns!

Chegando até aqui, você tem o conhecimento necessário para construir
**sites profissionais completos** — de landing pages a portfólios,
de blogs a interfaces de aplicações.

O próximo passo natural é aprender **JavaScript** (Módulo 4) para
adicionar interatividade real: menus que abrem/fecham, formulários
validados no cliente, requisições para APIs, animações controladas
por código e muito mais.
