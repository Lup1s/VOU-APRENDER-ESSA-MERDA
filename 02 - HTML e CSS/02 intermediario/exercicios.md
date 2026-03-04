# 📝 Exercícios — HTML e CSS Intermediário

> Os exercícios deste nível assumem que você concluiu o básico e
> entende a estrutura HTML, box model e seletores CSS.
> Aqui você vai aplicar HTML semântico, formulários e Flexbox.

---

## Exercício 01 — Estrutura Semântica (`ex01.html`)

Recrie a estrutura básica de um site de blog usando **apenas** tags semânticas.
Não use `<div>` onde existe uma tag semântica adequada.

**Requisitos:**
1. `<header>` com logo (texto) e `<nav>` com 4 links de menu
2. `<main>` com 2 `<article>` (posts do blog) e um `<aside>` (sidebar)
3. Cada `<article>` deve ter: `<header>` interno (título + data), `<p>` de conteúdo, `<footer>` interno (autor + link "Leia mais")
4. `<aside>` com uma lista de categorias
5. `<footer>` da página com copyright e links

No CSS, garanta que cada tag semântica seja visualmente identificável
(cores de fundo diferentes para cada seção).

---

## Exercício 02 — Tabela de Dados (`ex02.html`)

Crie uma **tabela de classificação** (como um ranking de jogo ou campeonato).

**Requisitos:**
1. `<thead>` com cabeçalhos: Posição, Jogador/Time, Pontos, Vitórias, Derrotas
2. `<tbody>` com pelo menos 6 linhas de dados
3. `<tfoot>` com um rodapé mostrando totais ou alguma info resumida
4. No CSS:
   - `border-collapse: collapse`
   - Linhas alternadas (zebra striping com `:nth-child(even)`)
   - Efeito `:hover` nas linhas
   - Cabeçalho com fundo escuro e texto branco
   - A linha do 1° lugar em destaque (classe especial)

---

## Exercício 03 — Formulário de Cadastro (`ex03.html`)

Crie um **formulário de cadastro** para um site fictício.

**Requisitos no HTML:**
1. Campos: nome completo, e-mail, senha, confirmar senha, data de nascimento, gênero (radio), interesses (checkbox — pelo menos 3 opções), estado (select), bio (textarea)
2. Todo campo deve ter um `<label>` associado corretamente (via `for`/`id`)
3. Campos obrigatórios devem ter o atributo `required`
4. Um botão "Cadastrar" (`type="submit"`) e um "Limpar" (`type="reset"`)

**Requisitos no CSS:**
- Container centralizado com `max-width` e `margin: auto`
- Cada campo em um container `.campo` com `display: flex; flex-direction: column; gap: 6px`
- Inputs/textarea/select com padding, border e `border-radius`
- Estilo de `:focus` com `border-color` diferente
- Botões estilizados com cores diferentes (cadastrar = azul, limpar = cinza)

---

## Exercício 04 — Navbar com Flexbox (`ex04.html`)

Crie uma **barra de navegação** profissional usando Flexbox.

**Requisitos:**
1. `<nav>` com `display: flex` e `justify-content: space-between`
2. Lado esquerdo: logo (texto com estilo) — `align-items: center`
3. Lado direito: lista de links horizontais com `gap`
4. A navbar deve ficar **fixa no topo** (`position: fixed; width: 100%`)
5. Links com efeito `:hover` (sublinhado que aparece ou cor muda)
6. Um link deve estar "ativo" (class `.ativo` com estilo diferente)
7. Adicione `padding-top` no body para o conteúdo não ficar atrás da navbar fixa
8. Um botão "CTA" na navbar (ex: "Entrar") com estilo diferente dos links normais

---

## Exercício 05 — Cards com Flexbox (`ex05.html`)

Crie uma **grade de cards** responsiva usando Flexbox.

**Requisitos:**
1. Um `<section>` container com `display: flex; flex-wrap: wrap; gap: 24px`
2. Pelo menos 6 cards — cada card é um `<article>` com:
   - Imagem (use picsum.photos ou similar)
   - Título (`<h3>`)
   - Descrição (`<p>`)
   - Uma tag/categoria (`<span>`)
   - Link "Ver mais"
3. Cada card usa `flex: 1 1 280px` (mínimo 280px, cresce para preencher)
4. Efeito `:hover` no card: `transform: translateY(-4px)` e sombra maior
5. Use `transition` para que o efeito hover seja suave

---

## Exercício 06 — Layout com Flexbox (`ex06.html`)

Crie um layout de **página completa** com sidebar usando Flexbox.

**Estrutura:**
```
[HEADER — largura total]
[MAIN ─────────────────────────────]
[SIDEBAR (260px fixo)] [CONTENT (flex: 1)]
[FOOTER — largura total]
```

**Requisitos:**
1. A área `main` usa `display: flex` com a sidebar e o conteúdo lado a lado
2. Sidebar com largura fixa: `flex: 0 0 260px`
3. Conteúdo principal: `flex: 1` (ocupa o resto)
4. Header e footer: fundo escuro, texto branco
5. Sidebar: fundo levemente diferente do content, com uma lista de links
6. O conteúdo principal: 3 "cards" de conteúdo empilhados verticalmente

---

## Exercício 07 — Galeria com Flexbox (`ex07.html`)

Crie uma **galeria de fotos** com Flexbox e efeito de overlay.

**Requisitos:**
1. Container com `display: flex; flex-wrap: wrap; gap: 8px`
2. Pelo menos 9 imagens (use picsum.photos com seeds diferentes)
3. Cada imagem em um `<figure>` com `position: relative`
4. Ao passar o mouse (`:hover`), um overlay escuro aparece sobre a imagem com um `<figcaption>` visível
5. Implemente o overlay usando `::after` ou um `<div class="overlay">` com `position: absolute`
6. Use `overflow: hidden` no `<figure>` e `transition` no overlay

---

## Exercício 08 — Posicionamento (`ex08.html`)

Crie uma página que demonstre os 4 tipos de `position` em ação.

**Requisitos:**
1. **relative**: Um botão de "fechar" (X) posicionado no canto superior direito de um card, usando `position: absolute` relativo ao card com `position: relative`
2. **fixed**: Uma navbar que fica visível ao fazer scroll pela página (conteúdo longo o suficiente para precisar de scroll — adicione muito texto ou muitos parágrafos)
3. **sticky**: Um título de seção que "gruda" no topo ao fazer scroll dentro de uma lista longa
4. **z-index**: Dois elementos que se sobrepõem — um com z-index maior deve ficar na frente

---

## Exercício 09 — Pseudo-classes e Efeitos (`ex09.html`)

Crie uma **lista de tarefas** demonstrando pseudo-classes em ação.

**Requisitos:**
1. Uma lista de itens (`<ul>`) com pelo menos 7 tarefas
2. Cada item: checkbox + texto da tarefa
3. CSS obrigatório:
   - `:hover` no item: fundo muda de cor
   - `:first-child` e `:last-child`: bordas ou estilos diferentes
   - `:nth-child(3n)`: a cada 3 itens, cor diferente
   - `input[type="checkbox"]:checked + label`: quando marcado, texto riscado e cor cinza
   - `:not(.concluido)`: itens não concluídos com cor normal
4. Um botão com efeito `:active` (aparência de "pressionado" ao clicar)
5. Inputs com `:focus` estilizado

---

## Exercício 10 — Variáveis CSS e Temas (`ex10.html`)

Crie uma **página de produto** usando variáveis CSS e implemente dois temas.

**Requisitos:**
1. Defina todas as cores, fontes e espaçamentos em variáveis no `:root`
2. A página deve ter: header, seção hero (produto em destaque), seção de benefícios (3 cards), footer
3. Crie um **tema alternativo** usando `[data-theme="alternativo"]` que muda as cores completamente (não apenas escurece — mude a identidade visual)
4. Dois botões no topo para alternar os temas — por enquanto mude manualmente o atributo no HTML para testar; o JavaScript para trocar automaticamente é do Módulo 4
5. Demonstre que trocando apenas `data-theme` no `<html>`, a página inteira muda de aparência

---

## 🏆 Desafio — Landing Page Completa (`desafio.html` + `desafio.css`)

Crie uma **landing page profissional** para um produto ou serviço fictício
(app, curso, jogo, startup — o que você quiser).

### Seções Obrigatórias:

**1. Navbar**
- Logo + links de menu + botão CTA
- `position: fixed`, Flexbox, efeito hover nos links

**2. Hero (seção principal)**
- Título grande e impactante
- Subtítulo descritivo
- Dois botões: "Começar agora" (primário) e "Saiba mais" (secundário)
- Fundo com cor gradiente (use: `background: linear-gradient(...)`)

**3. Features (3 características)**
- 3 cards lado a lado com Flexbox
- Cada card: ícone (emoji), título, descrição
- Efeito hover suave com `transition`

**4. Formulário de Interesse**
- Nome, e-mail, interesse (select), botão de envio
- Completamente estilizado

**5. Footer**
- Links, copyright, redes sociais

### Requisitos Técnicos:
- HTML totalmente semântico (header, nav, main, section, footer)
- CSS com variáveis para todas as cores
- Flexbox para todos os layouts
- `position: fixed` na navbar
- `transition` em pelo menos 3 elementos
- Fontes do Google Fonts
