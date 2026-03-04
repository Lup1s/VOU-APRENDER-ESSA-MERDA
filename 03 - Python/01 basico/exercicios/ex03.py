# ============================================================
# EXERCÍCIO 03 — Herança: Animal → Gato, Cachorro, Pássaro
# Nível: Básico
# Tema: Herança e polimorfismo
# ============================================================
#
# Crie uma hierarquia de classes de animais.
#
# REQUISITOS:
# 1. Classe Animal (base):
#    - Atributos: nome, idade
#    - Método falar() — retorna "..." (padrão genérico)
#    - Método apresentar() — retorna "Olá! Sou {nome}, tenho {idade} anos
#      e digo: {falar()}"
#
# 2. Classe Gato (herda de Animal):
#    - Atributo extra: cor_pelo
#    - Sobrescreve falar() → retorna "Miau!"
#
# 3. Classe Cachorro (herda de Animal):
#    - Atributo extra: raca
#    - Sobrescreve falar() → retorna "Au au!"
#    - Método extra buscar() → retorna "Fui buscar a bola!"
#
# 4. Classe Passaro (herda de Animal):
#    - Atributo extra: pode_voar (bool)
#    - Sobrescreve falar() → "Piu piu!" ou "Squawk!" se pode_voar=False
#
# RESULTADO ESPERADO:
# >>> g = Gato("Whiskers", 3, "cinza")
# >>> g.apresentar()
# 'Olá! Sou Whiskers, tenho 3 anos e digo: Miau!'
# >>> Cachorro("Rex", 5, "Labrador").buscar()
# 'Fui buscar a bola!'
#
# 💡 Dicas:
#   - Use super().__init__() no início de cada subclasse
#   - Sobrescrever = definir um método com o mesmo nome na subclasse
# ============================================================

class Animal:
    # SEU CÓDIGO AQUI
    pass


class Gato(Animal):
    # SEU CÓDIGO AQUI
    pass


class Cachorro(Animal):
    # SEU CÓDIGO AQUI
    pass


class Passaro(Animal):
    # SEU CÓDIGO AQUI
    pass


# ─── Teste seu código ───
if __name__ == "__main__":
    animais = [
        Gato("Whiskers", 3, "cinza"),
        Cachorro("Rex", 5, "Labrador"),
        Passaro("Polly", 2, pode_voar=True),
        Passaro("Tuco", 4, pode_voar=False),
    ]

    for animal in animais:
        print(animal.apresentar())

    print()

    # Polimorfismo — todos usam falar() de formas diferentes
    rex = Cachorro("Rex", 5, "Golden")
    print(rex.buscar())
