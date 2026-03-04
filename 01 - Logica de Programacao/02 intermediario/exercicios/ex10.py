# ============================================================
#  EXERCÍCIO 10 — Cifra de César
#  Nível: Intermediário
#  Tema: Strings, ord(), chr(), loops, funções, parâmetros
# ============================================================
#
#  A Cifra de César é uma criptografia simples:
#  cada letra é substituída pela letra N posições
#  adiante no alfabeto (circulando quando necessário).
#
#  Exemplo com deslocamento 3:
#    "abc"  →  "def"
#    "xyz"  →  "abc"   (volta para o início!)
#    "Luiz" →  "Oxlc"  (maiúsculas mantidas!)
#
#  Crie DUAS FUNÇÕES:
#
#  1. cifrar(texto, deslocamento)
#     → retorna o texto criptografado
#
#  2. decifrar(texto, deslocamento)
#     → retorna o texto original
#
#  REQUISITOS:
#  - Preservar letras MAIÚSCULAS e minúsculas
#  - NÃO alterar caracteres que não são letras
#    (espaços, pontuação, números ficam iguais)
#  - Use ord() para pegar o número da letra
#    e chr() para converter de volta para letra
#
#  💡 Dica — Como funciona:
#     ord('a') = 97   chr(97) = 'a'
#     ord('z') = 122  chr(122) = 'z'
#     ord('A') = 65   chr(65) = 'A'
#     ord('Z') = 90   chr(90) = 'Z'
#
#  💡 Para circular o alfabeto com minúsculas:
#     nova_pos = (ord(letra) - ord('a') + deslocamento) % 26
#     nova_letra = chr(nova_pos + ord('a'))
#
#  Depois de criar as funções, peça ao usuário um texto
#  e um deslocamento, mostre o texto cifrado e depois
#  decifre-o para provar que está correto.
#
# ============================================================

# SEU CÓDIGO AQUI
