# ============================================================
#  EXERCÍCIO 01 — Classificador Completo
#  Nível: Intermediário
#  Tema: Condicionais aninhadas, operadores lógicos
# ============================================================
#
#  Crie um programa que leia a NOTA (0-10) e a
#  FREQUÊNCIA (0-100%) de um aluno e determine a
#  situação final com TODAS as regras abaixo:
#
#  ┌──────────────────────────────────────────────────────┐
#  │ Aprovado diretamente: nota >= 7 E frequência >= 75%  │
#  │ Recuperação: nota entre 5 e 6.9 E frequência >= 75%  │
#  │ Reprovado por nota: nota < 5 (qualquer frequência)   │
#  │ Reprovado por falta: frequência < 75% (qualquer nota)│
#  │ Reprovado por ambos: nota < 5 E frequência < 75%     │
#  └──────────────────────────────────────────────────────┘
#
#  O programa deve exibir a situação exata do aluno com
#  uma mensagem explicando o MOTIVO.
#
#  Exemplo de saída:
#  ┌───────────────────────────────────────────────┐
#  │ Nota: 6.0   Frequência: 70%                   │
#  │ Situação: Reprovado por falta.                │
#  │ Motivo: frequência abaixo de 75%.             │
#  └───────────────────────────────────────────────┘
#
#  💡 Dica: Use condicionais ANINHADAS. Verifique a
#     frequência primeiro (if frequencia >= 75:),
#     e dentro desse bloco verifique a nota.
#
# ============================================================

# SEU CÓDIGO AQUI
