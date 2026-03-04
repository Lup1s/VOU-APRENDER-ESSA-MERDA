# ============================================================
#  EXERCÍCIO 01 — Fatorial Recursivo
#  Nível: Avançado
#  Tema: Recursão, caso base, caso recursivo
# ============================================================
#
#  Implemente a função fatorial(n) usando RECURSÃO.
#  (sem usar loops for ou while dentro da função)
#
#  REQUISITOS:
#  1. A função deve ter exatamente UM CASO BASE
#     e UM CASO RECURSIVO — identifique cada um
#     com um comentário no código
#
#  2. Tratar n = 0 corretamente (fatorial de 0 é 1)
#
#  3. Se n for NEGATIVO, retornar None e exibir
#     uma mensagem de erro
#
#  4. Testar com os valores: 0, 1, 5, 10, 12
#
#  Saída esperada:
#  ┌──────────────────────────────┐
#  │ fatorial(0)  = 1             │
#  │ fatorial(1)  = 1             │
#  │ fatorial(5)  = 120           │
#  │ fatorial(10) = 3628800       │
#  │ fatorial(12) = 479001600     │
#  └──────────────────────────────┘
#
#  BÔNUS: implemente também a versão ITERATIVA (com loop)
#  na função fatorial_iterativo(n) e compare os resultados.
#
#  💡 Raciocínio recursivo:
#     fatorial(5) = 5 × fatorial(4)
#     fatorial(4) = 4 × fatorial(3)
#     ...
#     fatorial(1) = 1  ← CASO BASE
#
# ============================================================

# SEU CÓDIGO AQUI
