# 📋 Exercícios — Nível Avançado

Bem-vindo ao nível avançado de HTML e CSS!  
Aqui você vai construir projetos com **CSS Grid, animações, responsividade real e boas práticas profissionais**.

---

## Lista de Exercícios

| Nº | Arquivo | Tema | Conceitos |
|----|---------|------|-----------|
| 01 | `ex01.html` | Grade de Fotos com CSS Grid | `grid-template-columns`, `fr`, `gap`, `grid-column/row span` |
| 02 | `ex02.html` | Layout de Revista com Grid Areas | `grid-template-areas`, layout complexo, responsivo |
| 03 | `ex03.html` | Dashboard de Dados | CSS Grid aninhado, cards com dados, layout profissional |
| 04 | `ex04.html` | Responsividade com Media Queries | `@media`, mobile-first, breakpoints, hamburger menu |
| 05 | `ex05.html` | Animações com @keyframes | `@keyframes`, `animation`, loading spinner, skeleton |
| 06 | `ex06.html` | Tipografia Fluida com clamp() | `clamp()`, `min()`, `max()`, `calc()`, `vw`, `rem` |
| 07 | `ex07.html` | Acessibilidade e ARIA | Roles ARIA, sr-only, focus-visible, contraste, navegação |
| 08 | `ex08.html` | SEO e Meta Tags | Open Graph, Twitter Cards, meta description, favicon |
| 09 | `ex09.html` | Dark Mode com Preferência do Sistema | `prefers-color-scheme`, `data-theme`, toggle automático |
| 10 | `ex10.html` | BEM + Arquitetura CSS | Nomenclatura BEM, CSS organizado, sem !important |
| 🏆 | `desafio.html` | Portfolio Profissional Completo | Todos os conceitos do avançado integrados |

---

## Como fazer os exercícios

1. Abra o arquivo `.html` correspondente
2. Leia os comentários no arquivo — eles explicam **o que fazer** e **como fazer**
3. Escreva o código onde está `<!-- SEU CÓDIGO AQUI -->`
4. Teste no navegador e compare com o resultado esperado descrito nos comentários

---

## Conceitos do Nível Avançado

### CSS Grid
- Sistema de layout 2D (colunas E linhas ao mesmo tempo)
- Diferente do Flexbox que é 1D (só colunas ou só linhas)
- Ideal para layouts de página inteira e dashboards

### Media Queries
- Tornam a página responsiva (funciona em celular, tablet, desktop)
- Abordagem mobile-first: começa pelo celular, adiciona para telas maiores
- `@media (min-width: 768px) { /* tablet+ */ }`

### @keyframes
- Define animações CSS puras (sem JavaScript)
- `animation: nome duração timing-function iteração`
- Útil para loading states, entradas de elementos, feedback visual

### Funções CSS modernas
- `clamp(min, ideal, max)` — valor que cresce com a tela mas tem limites
- `calc(100% - 48px)` — cálculos dentro do CSS
- `min()` e `max()` — escolhe o menor ou maior entre valores

### Acessibilidade
- Conteúdo deve funcionar para todos, inclusive usuários de leitor de tela
- `aria-label`, `role`, `.sr-only`, `:focus-visible`, contraste mínimo 4.5:1

---

## Progressão de Dificuldade

```
ex01 ──→ ex02 ──→ ex03   (CSS Grid: básico → areas → complexo)
ex04                      (Responsividade)
ex05 ──→ ex06             (Animações → Tipografia fluida)
ex07 ──→ ex08             (Acessibilidade → SEO)
ex09 ──→ ex10             (Dark mode → Arquitetura CSS)
         ↓
      desafio              (Portfolio completo: tudo junto!)
```

---

> 💡 **Dica:** Após completar os exercícios, tente abrir os arquivos
> no DevTools (F12) do navegador. A aba "Elements" mostra o HTML,
> "Styles" o CSS aplicado, e "Computed" os valores finais calculados.
> Experimente editar ao vivo — as mudanças aparecem instantaneamente!
