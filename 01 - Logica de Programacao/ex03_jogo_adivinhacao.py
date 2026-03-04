# ============================================
#  EXERCÍCIO 03 — Jogo de Adivinhação
#  Pratique: loops while, condicionais, random
# ============================================

import random

print("=== JOGO DE ADIVINHAÇÃO ===")
print("Estou pensando em um número entre 1 e 100...")
print("Você tem 7 tentativas!\n")

numero_secreto = random.randint(1, 100)
tentativas = 0
max_tentativas = 7
acertou = False

while tentativas < max_tentativas:
    tentativas += 1
    print(f"Tentativa {tentativas}/{max_tentativas}")
    
    chute = int(input("Seu chute: "))
    
    if chute == numero_secreto:
        print(f"\n🎉 PARABÉNS! Você acertou em {tentativas} tentativa(s)!")
        acertou = True
        break
    elif chute < numero_secreto:
        print("📈 Muito baixo! Tente um número MAIOR.\n")
    else:
        print("📉 Muito alto! Tente um número MENOR.\n")

if not acertou:
    print(f"\n😔 Que pena! O número era {numero_secreto}.")
    print("Tente novamente!")

# DESAFIO: guarde um histórico de tentativas e mostre no final
# DESAFIO 2: deixe o jogador escolher a dificuldade (fácil/médio/difícil)
