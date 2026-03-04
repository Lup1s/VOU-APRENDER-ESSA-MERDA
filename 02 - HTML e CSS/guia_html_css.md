# 🌐 HTML & CSS — Guia de Estudos

HTML e CSS são a **base da web**. Todo site que você já acessou foi construído com elas.

- **HTML** → Estrutura (o "esqueleto" da página)
- **CSS** → Estilo (cores, fontes, tamanhos, layout)

---

## 🧱 HTML — HyperText Markup Language

HTML usa **tags** para marcar o conteúdo. As tags geralmente têm abertura e fechamento:

```html
<tag> conteúdo </tag>
```

### Estrutura básica de todo HTML

```html
<!DOCTYPE html>
<html lang="pt-br">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>Título da aba do navegador</title>
    <link rel="stylesheet" href="style.css" />
  </head>
  <body>
    <!-- Tudo que aparece na tela fica aqui -->
  </body>
</html>
```

> 💡 `<head>` = configurações (invisível ao usuário)  
> 💡 `<body>` = conteúdo (o que aparece na tela)

---

### Tags mais usadas

#### Textos
```html
<h1>Título principal</h1>       <!-- maior -->
<h2>Subtítulo</h2>
<h3>Seção</h3>                  <!-- até h6 -->
<p>Um parágrafo de texto.</p>

<strong>Negrito</strong>
<em>Itálico</em>
<br />                          <!-- quebra de linha -->
<hr />                          <!-- linha horizontal -->
```

#### Listas
```html
<!-- Lista não ordenada (bolinhas) -->
<ul>
  <li>Item 1</li>
  <li>Item 2</li>
  <li>Item 3</li>
</ul>

<!-- Lista ordenada (números) -->
<ol>
  <li>Primeiro</li>
  <li>Segundo</li>
  <li>Terceiro</li>
</ol>
```

#### Links e Imagens
```html
<!-- Link -->
<a href="https://www.google.com" target="_blank">Abrir Google</a>

<!-- Imagem -->
<img src="foto.jpg" alt="Descrição da imagem" />
```

#### Contêineres (organização)
```html
<div>Bloco genérico (ocupa a linha inteira)</div>
<span>Inline genérico (ocupa só o conteúdo)</span>

<!-- Tags semânticas (use sempre que possível!) -->
<header>Cabeçalho do site</header>
<nav>Menu de navegação</nav>
<main>Conteúdo principal</main>
<section>Uma seção</section>
<article>Um artigo</article>
<footer>Rodapé do site</footer>
```

#### Formulários
```html
<form>
  <label for="nome">Nome:</label>
  <input type="text" id="nome" placeholder="Digite seu nome" />

  <label for="email">Email:</label>
  <input type="email" id="email" />

  <label for="senha">Senha:</label>
  <input type="password" id="senha" />

  <textarea placeholder="Mensagem..."></textarea>

  <button type="submit">Enviar</button>
</form>
```

---

## 🎨 CSS — Cascading Style Sheets

CSS define **como os elementos HTML aparecem** na tela.

### Como conectar CSS ao HTML

```html
<!-- Jeito 1: arquivo externo (RECOMENDADO) -->
<link rel="stylesheet" href="style.css" />

<!-- Jeito 2: dentro do HTML (evite em projetos grandes) -->
<style>
  p { color: red; }
</style>

<!-- Jeito 3: inline (evite sempre) -->
<p style="color: red;">texto</p>
```

### Sintaxe do CSS

```css
seletor {
    propriedade: valor;
    propriedade: valor;
}
```

### Seletores

```css
/* Por tag */
p { color: blue; }

/* Por classe (. antes do nome) */
.destaque { background-color: yellow; }

/* Por ID (# antes do nome) */
#titulo { font-size: 32px; }

/* Múltiplos seletores */
h1, h2, h3 { font-family: Arial; }

/* Filho direto */
div > p { margin: 0; }
```

### Propriedades essenciais

#### Texto e Fonte
```css
.texto {
    color: #333333;             /* cor do texto */
    font-size: 16px;            /* tamanho */
    font-family: Arial, sans-serif; /* fonte */
    font-weight: bold;          /* negrito */
    text-align: center;         /* alinhamento */
    text-decoration: none;      /* remove sublinhado de links */
    line-height: 1.6;           /* espaçamento entre linhas */
}
```

#### Box Model (todo elemento é uma "caixa")
```css
.caixa {
    width: 300px;               /* largura */
    height: 200px;              /* altura */
    padding: 20px;              /* espaço INTERNO */
    margin: 10px auto;          /* espaço EXTERNO (auto = centralizar) */
    border: 2px solid black;    /* borda */
    border-radius: 8px;         /* cantos arredondados */
}
```

#### Cores
```css
/* Várias formas de escrever a mesma cor */
color: red;                     /* nome */
color: #FF0000;                 /* hexadecimal */
color: rgb(255, 0, 0);          /* RGB */
color: rgba(255, 0, 0, 0.5);    /* RGB com transparência */
```

#### Background
```css
.fundo {
    background-color: #f0f0f0;
    background-image: url("imagem.jpg");
    background-size: cover;
    background-position: center;
}
```

#### Flexbox (layout moderno — APRENDA ISSO!)
```css
.container {
    display: flex;
    justify-content: center;    /* alinha horizontalmente */
    align-items: center;        /* alinha verticalmente */
    gap: 16px;                  /* espaço entre filhos */
    flex-wrap: wrap;            /* quebra linha se necessário */
}
```

#### Responsividade com Media Queries
```css
/* Estilos para telas menores que 768px (celular) */
@media (max-width: 768px) {
    .container {
        flex-direction: column;
    }
}
```

---

## 🏋️ Exercícios de HTML & CSS

| Arquivo | O que praticar |
|---------|----------------|
| `exercicios/ex01_perfil.html` | Estrutura HTML, tags de texto, listas |
| `exercicios/ex02_estilizando.html` | CSS básico, cores, fontes |
| `exercicios/ex03_cartao.html` | Box model, flexbox, border-radius |
| `exercicios/ex04_formulario.html` | Formulários HTML + estilo |
| `exercicios/ex05_portfolio.html` | Página completa de portfólio |

---

## 📚 Recursos

- [MDN HTML PT-BR](https://developer.mozilla.org/pt-BR/docs/Web/HTML)
- [MDN CSS PT-BR](https://developer.mozilla.org/pt-BR/docs/Web/CSS)
- [Flexbox Froggy](https://flexboxfroggy.com/#pt-br) — aprenda Flexbox jogando! 🐸
- [CSS Grid Garden](https://cssgridgarden.com/#pt-br) — aprenda Grid jogando! 🥕
- [Can I Use](https://caniuse.com/) — compatibilidade de recursos nos navegadores
