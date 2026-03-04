# ============================================================
# EXERCÍCIO 09 — dataclass Funcionário e Departamento
# Nível: Intermediário
# Tema: @dataclass, field, post_init, frozen, métodos
# ============================================================
#
# Crie um sistema de RH usando dataclasses.
#
# REQUISITOS:
# 1. @dataclass Funcionario:
#    - nome: str
#    - cargo: str
#    - salario: float
#    - departamento: str
#    - data_admissao: date (usa field com default_factory=date.today)
#    - ativo: bool = True
#    - Método calcular_bonus(percentual) → salario * percentual / 100
#    - Propriedade tempo_empresa → retorna quantos dias trabalha (hoje - admissao)
#    - __post_init__ que valida: salario >= 0, nome não vazio
#
# 2. @dataclass(order=True) Cargo:
#    - titulo: str
#    - nivel: int (1=júnior, 2=pleno, 3=sênior)
#    - salario_base: float
#    - O order=True permite comparar: Cargo("Júnior",1,...) < Cargo("Sênior",3,...)
#
# 3. @dataclass(frozen=True) Endereco:
#    - rua, numero, cidade, estado, cep
#    - Imutável — não pode modificar após criação
#
# 4. Função gerar_relatorio_rh(funcionarios) → imprime estatísticas:
#    - Total, média salarial, maior/menor salário, por departamento
#
# RESULTADO ESPERADO:
# >>> f = Funcionario("Ana", "Dev", 8000, "TI")
# >>> f.calcular_bonus(10)
# 800.0
# >>> f.tempo_empresa
# (número de dias desde admissão)
#
# 💡 Dicas:
#   - from dataclasses import dataclass, field
#   - from datetime import date
#   - __post_init__ roda após o __init__ gerado automaticamente
#   - field(default_factory=...) para valores mutáveis como list e date.today
# ============================================================

from dataclasses import dataclass, field
from datetime import date
from typing import List
from collections import defaultdict


@dataclass(order=True)
class Cargo:
    # SEU CÓDIGO AQUI
    pass


@dataclass(frozen=True)
class Endereco:
    # SEU CÓDIGO AQUI
    pass


@dataclass
class Funcionario:
    # SEU CÓDIGO AQUI
    pass


def gerar_relatorio_rh(funcionarios: List[Funcionario]):
    # SEU CÓDIGO AQUI
    pass


# ─── Teste seu código ───
if __name__ == "__main__":
    funcionarios = [
        Funcionario("Ana Silva",    "Dev Backend",    8500, "TI"),
        Funcionario("Bob Santos",   "Dev Frontend",   7800, "TI"),
        Funcionario("Carlos Lima",  "Analista RH",    6500, "RH"),
        Funcionario("Diana Costa",  "Gerente TI",    15000, "TI"),
        Funcionario("Eduardo Paz",  "Analista Fin",   7200, "Financeiro"),
        Funcionario("Flávia Melo",  "Dir. RH",       12000, "RH"),
    ]

    # Testes básicos
    f = funcionarios[0]
    print(f"Funcionário: {f.nome} — {f.cargo}")
    print(f"Salário: R$ {f.salario:,.2f}")
    print(f"Bônus 15%: R$ {f.calcular_bonus(15):.2f}")
    print(f"Tempo de empresa: {f.tempo_empresa} dias")

    # Testes de Cargo
    cargos = [
        Cargo("Júnior", 1, 4000),
        Cargo("Sênior", 3, 10000),
        Cargo("Pleno",  2, 7000),
    ]
    cargos.sort()
    print(f"\nCargos ordenados: {[c.titulo for c in cargos]}")

    # Testes de Endereço
    end = Endereco("Rua das Flores", "123", "São Paulo", "SP", "01310-000")
    print(f"\nEndereço: {end.rua}, {end.numero} — {end.cidade}/{end.estado}")
    try:
        end.cidade = "Rio"  # deve lançar erro — frozen!
    except Exception as e:
        print(f"Erro esperado: {type(e).__name__}: {e}")

    # Relatório
    print("\n")
    gerar_relatorio_rh(funcionarios)

    # Validação do __post_init__
    print("\n=== Testes de Validação ===")
    try:
        Funcionario("", "Dev", 5000, "TI")
    except ValueError as e:
        print(f"Erro esperado: {e}")

    try:
        Funcionario("Ana", "Dev", -1000, "TI")
    except ValueError as e:
        print(f"Erro esperado: {e}")
