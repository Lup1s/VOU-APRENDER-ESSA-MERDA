# ============================================================
#  EXERCÍCIO 04 — Adivinhe a Letra
#  Nível: Intermediário
#  Tema: Loop while True, break, continue, contadores
# ============================================================
#
#  Crie um JOGO onde:
#  1. O programa escolhe uma letra aleatória do alfabeto
#     Use: import random
#          letra_secreta = random.choice("abcdefghijklmnopqrstuvwxyz")
#
#  2. O usuário tem 5 TENTATIVAS para adivinhar
#
#  3. A cada tentativa errada, informe se a letra secreta
#     vem ANTES ou DEPOIS alfabeticamente da tentativa
#     (use comparação de strings: "a" < "b" é True)
#
#  4. Use BREAK para sair do loop quando acertar
#
#  5. Use CONTINUE para voltar ao início do loop se o
#     usuário digitar mais de 1 caractere (entrada inválida)
#
#  6. Ao final, informe se GANHOU ou PERDEU e revele a letra
#
#  Exemplo de saída:
#  ┌──────────────────────────────────────────────┐
#  │ Tentativa 1/5: m                             │
#  │ A letra secreta vem ANTES de 'm'.            │
#  │ Tentativa 2/5: f                             │
#  │ A letra secreta vem DEPOIS de 'f'.           │
#  │ Tentativa 3/5: j                             │
#  │ 🎉 Acertou em 3 tentativas!                  │
#  └──────────────────────────────────────────────┘
#
#  💡 Dica: Use while True com um contador de tentativas.
#     Quando atingir 5 tentativas sem acertar, use break.
#
# ============================================================

# SEU CÓDIGO AQUI
