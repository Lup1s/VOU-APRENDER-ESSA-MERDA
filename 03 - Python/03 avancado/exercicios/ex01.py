# ============================================================
# EXERCÍCIO 01 — Herança Múltipla e Mixins
# Nível: Avançado
# Tema: Herança múltipla, MRO, super() em cadeia, Mixins
# ============================================================
#
# Crie uma hierarquia de classes usando herança múltipla e
# o padrão Mixin para adicionar funcionalidades transversais.
#
# REQUISITOS:
#
# ── Mixins (classes de "funcionalidade extra") ────────────
# LogMixin:
#   - log(mensagem) → imprime "[NomeClasse] mensagem"
#   - historico: list — armazena todos os logs
#
# SerializacaoMixin:
#   - to_dict() → converte atributos públicos para dicionário
#   - to_json() → serializa para string JSON
#
# ValidacaoMixin:
#   - validar() → deve ser sobrescrito pelas subclasses
#   - e_valido() → bool, chama validar() e retorna True se sem exceções
#
# ── Classes principais ────────────────────────────────────
# Entidade (base):
#   - id: int, criado_em: datetime
#
# Pessoa(Entidade, LogMixin, SerializacaoMixin, ValidacaoMixin):
#   - nome: str, email: str, idade: int
#   - validar(): checa nome não vazio, email com @, 0 < idade < 150
#
# Funcionario(Pessoa):
#   - cargo: str, salario: float
#   - validar(): chama super().validar() + valida salario >= 0
#
# Gerente(Funcionario):
#   - subordinados: list de Funcionario
#   - adicionar_subordinado(func)
#   - to_dict(): adiciona lista de nomes dos subordinados
#
# RESULTADO ESPERADO:
# >>> g = Gerente(1, "Ana", "ana@co.com", 35, "Gerente TI", 15000)
# >>> g.log("Adicionou subordinado")
# [Gerente] Adicionou subordinado
# >>> g.to_json()
# '{"id": 1, "nome": "Ana", ...}'
# >>> g.e_valido()
# True
#
# 💡 Dicas:
#   - Mixins não devem ter __init__ (ou devem chamar super().__init__())
#   - super() em herança múltipla percorre o MRO inteiro
#   - import json; vars(self) retorna o dict de atributos do objeto
# ============================================================

import json
from datetime import datetime
from typing import List


class LogMixin:
    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__(**kwargs)

    def log(self, mensagem: str):
        # SEU CÓDIGO AQUI
        pass

    @property
    def historico(self) -> list:
        # SEU CÓDIGO AQUI — armazene em self._historico
        pass


class SerializacaoMixin:
    def to_dict(self) -> dict:
        # SEU CÓDIGO AQUI — retorna dict com atributos públicos (não começam com _)
        pass

    def to_json(self) -> str:
        # SEU CÓDIGO AQUI — usa to_dict()
        pass


class ValidacaoMixin:
    def validar(self):
        """Sobrescrever nas subclasses. Lançar ValueError se inválido."""
        pass

    def e_valido(self) -> bool:
        # SEU CÓDIGO AQUI
        pass


class Entidade:
    def __init__(self, id: int, **kwargs):
        super().__init__(**kwargs)  # repassa para os outros __init__ no MRO
        self.id = id
        self.criado_em = datetime.now()


class Pessoa(Entidade, LogMixin, SerializacaoMixin, ValidacaoMixin):
    def __init__(self, id: int, nome: str, email: str, idade: int, **kwargs):
        super().__init__(id=id, **kwargs)
        self.nome = nome
        self.email = email
        self.idade = idade

    def validar(self):
        # SEU CÓDIGO AQUI
        pass


class Funcionario(Pessoa):
    def __init__(self, id: int, nome: str, email: str, idade: int,
                 cargo: str, salario: float, **kwargs):
        super().__init__(id=id, nome=nome, email=email, idade=idade, **kwargs)
        self.cargo = cargo
        self.salario = salario

    def validar(self):
        # SEU CÓDIGO AQUI — chama super().validar() + valida salário
        pass


class Gerente(Funcionario):
    def __init__(self, id: int, nome: str, email: str, idade: int,
                 cargo: str, salario: float):
        super().__init__(id=id, nome=nome, email=email, idade=idade,
                         cargo=cargo, salario=salario)
        self._subordinados: List[Funcionario] = []

    def adicionar_subordinado(self, func: Funcionario):
        # SEU CÓDIGO AQUI — também registra no log!
        pass

    def to_dict(self) -> dict:
        # SEU CÓDIGO AQUI — inclui lista de nomes dos subordinados
        pass


# ─── Teste seu código ───
if __name__ == "__main__":
    print("=== MRO ===")
    print(Gerente.__mro__)

    print("\n=== Criando funcionários ===")
    f1 = Funcionario(2, "Bob Santos",   "bob@co.com",   28, "Dev Backend", 8000)
    f2 = Funcionario(3, "Carlos Lima",  "carlos@co.com", 32, "Dev Frontend", 7500)
    g  = Gerente(1, "Ana Silva", "ana@co.com", 38, "Gerente TI", 15000)

    g.adicionar_subordinado(f1)
    g.adicionar_subordinado(f2)

    print("\n=== Serialização ===")
    print(g.to_json())

    print("\n=== Validação ===")
    print(f"Gerente válido: {g.e_valido()}")
    print(f"Funcionário válido: {f1.e_valido()}")

    # Funcionário inválido
    f_invalido = Funcionario(99, "", "invalido", 200, "X", -1)
    print(f"Funcionário inválido: {f_invalido.e_valido()}")

    print("\n=== Histórico de Logs ===")
    for entrada in g.historico:
        print(f"  {entrada}")
