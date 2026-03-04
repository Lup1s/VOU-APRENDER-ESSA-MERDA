# 📝 Exercícios — HTML e CSS Básico

> Cada exercício está em um arquivo `.html` separado dentro da pasta `exercicios/`.
> Abra o arquivo no VS Code, leia as instruções nos comentários e
> faça o código. Para ver o resultado, abra o arquivo no navegador
> (clique com botão direito → "Open with Live Server" se tiver a extensão,
> ou clique duas vezes no arquivo).
>
> **Regra:** Não copie e cole código. Digite você mesmo — isso é essencial
> para a memória muscular e para realmente aprender.

---

## Exercício 01 — Minha Primeira Página (`ex01.html`)

Crie a estrutura completa de uma página HTML do zero **sem usar o atalho `!`**.
Escreva cada tag na mão para memorizar a estrutura.

**Requisitos:**
1. Declare o DOCTYPE corretamente
2. Defina o idioma como português brasileiro
3. Configure o charset e o viewport corretamente
4. Coloque um título na aba: `"Minha Primeira Página"`
5. No `<body>`, adicione:
   - Um `<h1>` com seu nome
   - Um `<p>` apresentando você em pelo menos 2 frases
   - Um segundo `<p>` descrevendo por que você quer aprender programação
6. No CSS (dentro de `<style>`), deixe o fundo do body levemente cinza
   (`#f5f5f5`) e o texto em `#333`

**Resultado esperado no navegador:**
```
[Fundo cinza claro]
[Seu Nome]     ← h1, grande
[Texto de apresentação...]
[Por que quero aprender...]
```

---

## Exercício 02 — Hierarquia de Títulos (`ex02.html`)

Crie uma página que seja um **índice de um livro fictício**, demonstrando
o uso correto dos 6 níveis de títulos.

**Requisitos:**
1. O `<h1>` é o título do livro (apenas 1 na página)
2. Pelo menos 3 `<h2>` (capítulos)
3. Pelo menos 2 `<h3>` dentro de um capítulo (seções)
4. Pelo menos 1 `<h4>` (subseção)
5. Cada título deve ser acompanhado de um `<p>` com pelo menos uma frase
   descrevendo o conteúdo imaginário daquela seção
6. No CSS, dê cores diferentes para cada nível de título

**💡 Dica:** Invente um tema que te interesse: jogo, livro de ficção,
manual de programação, guia de culinária — qualquer coisa!

---

## Exercício 03 — Links e Navegação (`ex03.html`)

Crie uma página com uma seção de links úteis para estudar programação.

**Requisitos:**
1. Um `<h1>` chamado "Meus Links de Estudo"
2. Pelo menos 3 seções (use `<h2>` para cada), por exemplo:
   - "Aprender HTML/CSS"
   - "Aprender Python"
   - "Ferramentas"
3. Dentro de cada seção, uma lista `<ul>` com pelo menos 3 links reais
   de sites que você usaria para estudar (Google, YouTube, documentações...)
4. Todos os links devem abrir em **nova aba** (atributo correto!)
5. Um link âncora no topo que leva para o rodapé da página
6. Um `<footer>` no final com um link de e-mail fictício

**💡 Dica:** Pesquise sites reais de estudo enquanto faz o exercício —
você já está aprendendo o conteúdo e o HTML ao mesmo tempo!

---

## Exercício 04 — Listas (`ex04.html`)

Crie uma página chamada **"Meu Guia de Estudos"** usando apenas listas.

**Requisitos:**
1. Uma lista **ordenada** com os módulos de estudo na ordem que você vai aprender
   (pelo menos 5 itens)
2. Uma lista **não-ordenada** com tecnologias que você quer aprender no futuro
   (pelo menos 6 itens)
3. Uma lista **aninhada** (lista dentro de lista) mostrando um módulo
   dividido em sub-tópicos (pelo menos 2 níveis de profundidade)
4. No CSS: remova os marcadores padrão da lista não-ordenada e substitua
   por um emoji de sua escolha usando `list-style-type`
   (ex: `list-style-type: "✅ "`)

---

## Exercício 05 — Imagens e Figuras (`ex05.html`)

Crie uma galeria simples com pelo menos **4 imagens da internet**.

**Requisitos:**
1. Use imagens reais da internet (URLs de sites como Unsplash, Wikipedia, etc.)
2. Cada imagem deve ter um `alt` text **descritivo e útil**
3. Defina `width="300"` em todas as imagens para padronizar o tamanho
4. Abaixo de cada imagem, coloque um `<p>` ou `<figcaption>` descrevendo-a
5. Pelo menos uma imagem deve ser um link que abre a imagem em tamanho
   original ao clicar (dica: envolva `<img>` com `<a>`)
6. Adicione pelo menos uma imagem que **propositalmente tenha um link quebrado**
   para você ver como o alt text aparece quando a imagem não carrega

---

## Exercício 06 — Primeiros Estilos (`ex06.html`)

Crie uma página de **perfil simples** e estilize ela com CSS externo
(arquivo `ex06.css` separado, linkado no HTML).

**Requisitos no HTML:**
1. Foto (imagem da internet ou placeholder)
2. Seu nome em `<h1>`
3. Uma frase de apresentação em `<p>`
4. Uma lista de habilidades

**Requisitos no CSS (em `ex06.css`):**
1. Fonte diferente da padrão (use Google Fonts ou `font-family` com fallbacks)
2. Cor de fundo para o body
3. Cor de texto diferente do preto padrão
4. A imagem com `border-radius: 50%` para ficar circular
5. O `<h1>` com uma cor especial
6. Os itens da lista com cor de texto diferente do texto normal

---

## Exercício 07 — Classes e IDs (`ex07.html`)

Crie uma página de **notícias** que demonstre o uso de classes e IDs.

**Requisitos:**
1. Um `<header>` com `id="cabecalho"` — estilize com fundo escuro e texto branco
2. Pelo menos 3 "cards de notícia" (cada um em `<div>`) com a **classe** `noticia`
3. O primeiro card também deve ter a classe `destaque` (notícia em evidência)
   — estilize para ter aparência diferente (maior, outra cor de fundo, etc.)
4. No CSS:
   - `.noticia`: borda, padding, margin-bottom
   - `.destaque`: cor de fundo especial, texto maior
   - `#cabecalho`: fundo, cor, padding
5. Demonstre o agrupamento de seletores: `h2, h3 { ... }`

---

## Exercício 08 — Box Model (`ex08.html`)

Crie uma página que **demonstre visualmente o box model** — onde cada
camada (margin, border, padding, content) é claramente visível.

**Requisitos:**
1. Adicione no início do CSS: `* { box-sizing: border-box; }`
2. Crie 3 caixas (`<div>`) uma ao lado da outra (use `display: inline-block`)
3. Cada caixa deve ter:
   - Tamanho definido (`width` e `height`)
   - `padding` diferente em cada caixa (pequeno, médio, grande)
   - `border` com estilo diferente em cada (solid, dashed, dotted)
   - `margin` para espaçamento entre elas
   - Cor de fundo diferente
4. Crie uma 4ª caixa centralizada na página (`margin: 0 auto`) com
   `max-width: 600px` que contenha um parágrafo de texto

---

## Exercício 09 — Cores e Backgrounds (`ex09.html`)

Crie uma página que demonstre os **4 formatos de cor** do CSS e uso de backgrounds.

**Requisitos:**
1. Crie 4 seções (`<div>` ou `<section>`), uma para cada formato de cor:
   - Seção 1: cor de fundo com **nome** (ex: `background: coral`)
   - Seção 2: cor de fundo com **hexadecimal** (ex: `background: #2196F3`)
   - Seção 3: cor de fundo com **rgb()** e o texto com **rgba()** (para ver a transparência)
   - Seção 4: cor de fundo com **hsl()** — crie 3 variações do mesmo matiz
     mudando apenas a luminosidade
2. Cada seção deve ter padding suficiente para o conteúdo respirar
3. Garanta que todas as seções tenham **contraste adequado** entre fundo e texto

---

## Exercício 10 — Tipografia (`ex10.html`)

Crie um **artigo completo** sobre qualquer assunto que você goste,
demonstrando todas as propriedades de tipografia.

**Requisitos no HTML:**
- `<h1>`, `<h2>`, `<h3>` (hierarquia)
- Parágrafos com `<strong>`, `<em>`, `<mark>`, `<del>`
- Uma citação em `<blockquote>`

**Requisitos no CSS (no mínimo):**
1. `font-family` com Google Fonts (escolha uma fonte para títulos e outra para o corpo)
2. `font-size` em `rem` para todos os textos
3. `line-height` de 1.6 nos parágrafos (legível!)
4. `text-align: justify` nos parágrafos
5. `letter-spacing` nos títulos
6. `text-transform: uppercase` no `<h1>`
7. `max-width: 700px` e `margin: 0 auto` no artigo (largura de leitura confortável)
8. `blockquote` estilizado: borda à esquerda, fundo diferente, itálico

---

## 🏆 Desafio — Página de Perfil Completa (`desafio.html` + `desafio.css`)

Crie uma **página de perfil pessoal** usando tudo que você aprendeu.
É a sua "carteirinha de desenvolvedor" — pode ser fictícia ou real.

### Seções Obrigatórias:

**1. Header / Capa**
- Fundo colorido (sua cor favorita)
- Foto (circular com `border-radius: 50%`)
- Seu nome em `<h1>`
- Sua "tagline" (ex: "Futuro Desenvolvedor Full Stack")

**2. Sobre Mim**
- 2-3 parágrafos se apresentando
- Use `<strong>` e `<em>` para destacar partes importantes

**3. Habilidades**
- Lista de tecnologias que você está aprendendo
- Use emojis como marcadores de lista

**4. Projetos (pode ser fictício)**
- Pelo menos 2 "cards" de projeto
- Cada card: nome do projeto, descrição breve, link fictício

**5. Contato**
- Links para redes sociais (podem ser `#` se não quiser colocar os reais)
- Link de e-mail

### Requisitos de CSS:
- Arquivo CSS externo (`desafio.css`)
- `* { box-sizing: border-box; }` no início
- Uso de pelo menos 3 classes reutilizáveis
- Uso correto de `margin` e `padding`
- Pelo menos uma cor em hexadecimal e uma em `rgba()`
- Fonte do Google Fonts
- `max-width` e `margin: 0 auto` para centralizar o conteúdo

> 💡 Esta página vai crescer com você ao longo dos estudos.
> Guarde ela — ao aprender Flexbox (intermediário) e Grid (avançado),
> você vai melhorá-la progressivamente!
