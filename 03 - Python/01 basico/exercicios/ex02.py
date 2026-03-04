# ============================================================
# EXERCÍCIO 02 — Classe Carro com Atributos
# Nível: Básico
# Tema: Classes e Objetos — atributos de instância vs classe
# ============================================================
#
# Crie uma classe Carro que controle informações sobre um veículo.
#
# REQUISITOS:
# 1. Atributo de CLASSE: total_carros (conta quantos carros foram criados)
# 2. Atributos de INSTÂNCIA: marca, modelo, ano, velocidade_atual (começa em 0)
# 3. Método acelerar(valor) — aumenta velocidade_atual até o máximo de 200
# 4. Método frear(valor) — diminui velocidade_atual até o mínimo de 0
# 5. Método info() — retorna string com todas as informações do carro
# 6. Método de classe criar_classico(marca, modelo) que cria um
#    carro com ano=1980
#
# RESULTADO ESPERADO:
# >>> c1 = Carro("Toyota", "Corolla", 2022)
# >>> c2 = Carro("Honda", "Civic", 2020)
# >>> Carro.total_carros
# 2
# >>> c1.acelerar(80)
# >>> c1.velocidade_atual
# 80
# >>> c2.info()
# Honda Civic (2020) — 0 km/h
#
# 💡 Dicas:
#   - Atributo de classe fica fora do __init__, direto na classe
#   - total_carros += 1 deve estar dentro do __init__
#   - Use @classmethod para o método criar_classico
# ============================================================

class Carro:
    total_carros = 0

    # SEU CÓDIGO AQUI
    pass


# ─── Teste seu código ───
if __name__ == "__main__":
    c1 = Carro("Toyota", "Corolla", 2022)
    c2 = Carro("Honda", "Civic", 2020)
    c3 = Carro.criar_classico("Volkswagen", "Fusca")

    print(f"Total de carros criados: {Carro.total_carros}")  # 3

    c1.acelerar(120)
    c1.acelerar(100)   # não deve passar de 200
    print(c1.info())

    c1.frear(50)
    print(f"Após frear: {c1.velocidade_atual} km/h")

    print(c3.info())   # deve ter ano=1980
