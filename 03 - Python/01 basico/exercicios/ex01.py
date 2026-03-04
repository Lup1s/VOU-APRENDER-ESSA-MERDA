# ============================================================
# EXERCÍCIO 01 — Classe Produto
# Nível: Básico
# Tema: Classes e Objetos
# ============================================================
#
# Crie uma classe chamada Produto que represente um item
# de uma loja virtual.
#
# REQUISITOS:
# 1. A classe deve ter os atributos: nome, preco e estoque
# 2. Crie um método descricao() que retorne uma string formatada
#    com todas as informações do produto
# 3. Crie um método esta_disponivel() que retorne True se
#    estoque > 0, e False caso contrário
# 4. Crie um método vender(quantidade) que:
#    - Diminui o estoque pelo valor de quantidade
#    - Lança um ValueError se não houver estoque suficiente
#    - Retorna o valor total da venda (preco * quantidade)
#
# RESULTADO ESPERADO:
# >>> p = Produto("Notebook", 3500.00, 10)
# >>> print(p.descricao())
# Produto: Notebook | Preço: R$ 3500.00 | Estoque: 10 unidades
# >>> p.esta_disponivel()
# True
# >>> p.vender(3)
# 10500.0
# >>> p.estoque
# 7
#
# 💡 Dicas:
#   - Use f-strings para formatar a string de descrição
#   - Lembre de usar self. para acessar atributos dentro da classe
# ============================================================

class Produto:
    # SEU CÓDIGO AQUI
    pass


# ─── Teste seu código ───
if __name__ == "__main__":
    p = Produto("Notebook", 3500.00, 10)
    print(p.descricao())
    print("Disponível:", p.esta_disponivel())

    total = p.vender(3)
    print(f"Venda de 3 unidades: R$ {total:.2f}")
    print(f"Estoque restante: {p.estoque}")

    try:
        p.vender(100)  # deve lançar ValueError
    except ValueError as e:
        print(f"Erro esperado: {e}")
