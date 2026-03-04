# ============================================================
# EXERCÍCIO 02 — Vetor2D com Dunder Methods
# Nível: Intermediário
# Tema: Dunder methods — __add__, __mul__, __eq__, __str__, etc.
# ============================================================
#
# Crie uma classe Vetor2D que suporta operações matemáticas
# usando os dunder methods.
#
# REQUISITOS:
# 1. __init__(x, y) — armazena as coordenadas
# 2. __str__ → "(x, y)" formatado com 2 casas decimais
# 3. __repr__ → "Vetor2D(x, y)"
# 4. __add__ → soma dois vetores
# 5. __sub__ → subtrai dois vetores
# 6. __mul__ → multiplica por escalar (v * 3) OU produto escalar (v * w)
# 7. __truediv__ → divide por escalar (v / 2)
# 8. __neg__ → inverte o vetor (-v)
# 9. __abs__ → magnitude do vetor (raiz de x²+y²)
# 10. __eq__ → compara dois vetores
# 11. __len__ → retorna 2 (dimensões do vetor)
# 12. __iter__ → permite desempacotamento: x, y = meu_vetor
# 13. Método normalizar() → vetor unitário (magnitude = 1)
# 14. Método angulo_com(outro) → ângulo em graus entre dois vetores
#
# RESULTADO ESPERADO:
# >>> v1 = Vetor2D(3, 4)
# >>> v2 = Vetor2D(1, 2)
# >>> v1 + v2
# Vetor2D(4, 6)
# >>> v1 * 2
# Vetor2D(6, 8)
# >>> abs(v1)
# 5.0
# >>> x, y = v1
# >>> x, y
# 3, 4
#
# 💡 Dicas:
#   - import math — math.sqrt, math.acos, math.degrees
#   - Para __iter__, use yield x; yield y
#   - Produto escalar: x1*x2 + y1*y2
#   - Ângulo: acos(v1·v2 / (|v1| * |v2|))
# ============================================================

import math


class Vetor2D:
    def __init__(self, x: float, y: float):
        # SEU CÓDIGO AQUI
        pass

    def __str__(self) -> str:
        # SEU CÓDIGO AQUI
        pass

    def __repr__(self) -> str:
        # SEU CÓDIGO AQUI
        pass

    def __add__(self, outro: "Vetor2D") -> "Vetor2D":
        # SEU CÓDIGO AQUI
        pass

    def __sub__(self, outro: "Vetor2D") -> "Vetor2D":
        # SEU CÓDIGO AQUI
        pass

    def __mul__(self, valor) -> "float | Vetor2D":
        # SEU CÓDIGO AQUI
        # Se valor é número → escalar  |  Se Vetor2D → produto escalar
        pass

    def __truediv__(self, escalar: float) -> "Vetor2D":
        # SEU CÓDIGO AQUI
        pass

    def __neg__(self) -> "Vetor2D":
        # SEU CÓDIGO AQUI
        pass

    def __abs__(self) -> float:
        # SEU CÓDIGO AQUI
        pass

    def __eq__(self, outro: object) -> bool:
        # SEU CÓDIGO AQUI
        pass

    def __len__(self) -> int:
        # SEU CÓDIGO AQUI
        pass

    def __iter__(self):
        # SEU CÓDIGO AQUI
        pass

    def normalizar(self) -> "Vetor2D":
        # SEU CÓDIGO AQUI
        pass

    def angulo_com(self, outro: "Vetor2D") -> float:
        # SEU CÓDIGO AQUI — retorna ângulo em graus
        pass


# ─── Teste seu código ───
if __name__ == "__main__":
    v1 = Vetor2D(3, 4)
    v2 = Vetor2D(1, 2)

    print(f"v1 = {v1}")
    print(f"v2 = {v2}")
    print(f"v1 + v2 = {v1 + v2}")
    print(f"v1 - v2 = {v1 - v2}")
    print(f"v1 * 2  = {v1 * 2}")
    print(f"v1 / 2  = {v1 / 2}")
    print(f"-v1     = {-v1}")
    print(f"|v1|    = {abs(v1)}")
    print(f"v1 · v2 = {v1 * v2}")  # produto escalar
    print(f"v1 == v2: {v1 == v2}")
    print(f"v1 == Vetor2D(3,4): {v1 == Vetor2D(3, 4)}")
    print(f"len(v1) = {len(v1)}")

    x, y = v1
    print(f"Desempacotamento: x={x}, y={y}")

    n = v1.normalizar()
    print(f"v1 normalizado: {n}  (magnitude ≈ {abs(n):.6f})")

    angulo = v1.angulo_com(v2)
    print(f"Ângulo entre v1 e v2: {angulo:.2f}°")
