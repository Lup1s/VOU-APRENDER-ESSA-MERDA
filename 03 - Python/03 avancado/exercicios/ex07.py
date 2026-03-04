# ============================================================
# EXERCÍCIO 07 — Design Patterns: Singleton, Observer, Strategy
# Nível: Avançado
# Tema: Padrões de Projeto (GoF) em Python
# ============================================================
#
# Implemente 4 design patterns clássicos.
#
# ── PADRÃO 1: Singleton ───────────────────────────────────
# Crie Configuracoes com:
# - Atributos: debug, versao, banco_url, log_level
# - Deve ser singleton: Configuracoes() == Configuracoes() is True
# - Método carregar_env(**vars) — define as configurações
# - Método resetar() — para facilitar testes
#
# ── PADRÃO 2: Observer (Event Emitter) ────────────────────
# Crie EventBus com:
# - on(evento, callback) — registra ouvinte
# - off(evento, callback) — remove ouvinte
# - emit(evento, *args, **kwargs) — notifica todos os ouvintes
# - once(evento, callback) — ouvinte que se remove após ser chamado
#
# ── PADRÃO 3: Strategy ────────────────────────────────────
# Crie um sistema de ordenação com estratégias intercambiáveis:
# - EstrategiaOrdenacao (ABC) com método ordenar(lista)
# - BubbleSort, SelectionSort, PythonSort (usa sorted())
# - Sorter(estrategia) — usa a estratégia injetada
#
# ── PADRÃO 4: Chain of Responsibility ─────────────────────
# Crie uma cadeia de validações para um formulário:
# - Validador (base) com proximo(validador) e verificar(dados)
# - ValidarCamposObrigatorios → ValidarTipos → ValidarFormatos
# - Cada um processa e passa para o próximo se OK
#
# RESULTADO ESPERADO:
# c1 = Configuracoes(); c2 = Configuracoes()
# >>> c1 is c2
# True
#
# 💡 Dicas:
#   - Singleton: override __new__, checar cls._instancia
#   - Observer: use defaultdict(list) para os listeners
#   - Strategy: use ABC + @abstractmethod
#   - Chain: cada Handler tem referência ao próximo
# ============================================================

from abc import ABC, abstractmethod
from collections import defaultdict
from typing import Callable, Optional, List


# ═══════════════════════════════════════════════════════════
# PADRÃO 1 — SINGLETON
# ═══════════════════════════════════════════════════════════

class Configuracoes:
    _instancia = None

    def __new__(cls):
        # SEU CÓDIGO AQUI
        pass

    def __init__(self):
        # SEU CÓDIGO AQUI
        # Atenção: use if not hasattr para não reinicializar
        pass

    def carregar_env(self, **vars):
        # SEU CÓDIGO AQUI
        pass

    @classmethod
    def resetar(cls):
        cls._instancia = None


# ═══════════════════════════════════════════════════════════
# PADRÃO 2 — OBSERVER (EventBus)
# ═══════════════════════════════════════════════════════════

class EventBus:
    def __init__(self):
        # SEU CÓDIGO AQUI — use defaultdict(list) para listeners
        pass

    def on(self, evento: str, callback: Callable):
        # SEU CÓDIGO AQUI
        pass

    def off(self, evento: str, callback: Callable):
        # SEU CÓDIGO AQUI
        pass

    def emit(self, evento: str, *args, **kwargs):
        # SEU CÓDIGO AQUI
        pass

    def once(self, evento: str, callback: Callable):
        # SEU CÓDIGO AQUI — cria wrapper que se remove após primeira chamada
        pass


# ═══════════════════════════════════════════════════════════
# PADRÃO 3 — STRATEGY
# ═══════════════════════════════════════════════════════════

class EstrategiaOrdenacao(ABC):
    @abstractmethod
    def ordenar(self, lista: list) -> list:
        ...

    def __str__(self) -> str:
        return self.__class__.__name__


class BubbleSort(EstrategiaOrdenacao):
    def ordenar(self, lista: list) -> list:
        # SEU CÓDIGO AQUI — implementação O(n²)
        pass


class SelectionSort(EstrategiaOrdenacao):
    def ordenar(self, lista: list) -> list:
        # SEU CÓDIGO AQUI — implementação O(n²)
        pass


class PythonSort(EstrategiaOrdenacao):
    def ordenar(self, lista: list) -> list:
        # SEU CÓDIGO AQUI — use sorted()
        pass


class Sorter:
    def __init__(self, estrategia: EstrategiaOrdenacao):
        self._estrategia = estrategia

    @property
    def estrategia(self):
        return self._estrategia

    @estrategia.setter
    def estrategia(self, nova: EstrategiaOrdenacao):
        self._estrategia = nova

    def executar(self, lista: list) -> list:
        return self._estrategia.ordenar(lista)


# ═══════════════════════════════════════════════════════════
# PADRÃO 4 — CHAIN OF RESPONSIBILITY
# ═══════════════════════════════════════════════════════════

class Validador(ABC):
    def __init__(self):
        self._proximo: Optional["Validador"] = None

    def proximo(self, validador: "Validador") -> "Validador":
        self._proximo = validador
        return validador  # permite encadeamento fluente

    def verificar(self, dados: dict) -> dict:
        """Verifica e passa para o próximo se OK."""
        # SEU CÓDIGO AQUI — chamar self._proximo.verificar(dados) se OK
        pass

    @abstractmethod
    def _validar(self, dados: dict):
        """Lança ValueError se inválido."""
        ...


class ValidarCamposObrigatorios(Validador):
    def __init__(self, campos: List[str]):
        super().__init__()
        self.campos = campos

    def _validar(self, dados: dict):
        # SEU CÓDIGO AQUI — verifica se todos os campos existem e não são vazios
        pass


class ValidarTipos(Validador):
    def __init__(self, tipos: dict):
        super().__init__()
        self.tipos = tipos  # {"nome": str, "idade": int, "email": str}

    def _validar(self, dados: dict):
        # SEU CÓDIGO AQUI — verifica se cada campo tem o tipo correto
        pass


class ValidarFormatos(Validador):
    def _validar(self, dados: dict):
        # SEU CÓDIGO AQUI — verifica:
        # - email: contém "@" e "." após "@"
        # - idade: entre 0 e 150
        # - nome: pelo menos 2 palavras
        pass


# ─── Teste seu código ───
if __name__ == "__main__":
    import time

    print("=== SINGLETON ===")
    c1 = Configuracoes()
    c2 = Configuracoes()
    print(f"c1 is c2: {c1 is c2}")   # True
    c1.carregar_env(debug=True, versao="2.0", log_level="DEBUG")
    print(f"c2.versao: {c2.versao}")  # "2.0" — mesma instância!

    print("\n=== OBSERVER ===")
    bus = EventBus()
    log = []

    bus.on("pedido", lambda p: log.append(f"Pedido recebido: {p}"))
    bus.on("pedido", lambda p: log.append(f"Estoque atualizado para: {p}"))

    chamou_once = []
    bus.once("pedido", lambda p: chamou_once.append(p))

    bus.emit("pedido", "Notebook Dell")
    bus.emit("pedido", "Mouse Logitech")

    print(f"Eventos capturados: {len(log)}")
    for msg in log:
        print(f"  {msg}")
    print(f"Once chamado {len(chamou_once)} vez (esperado 1): {chamou_once}")

    print("\n=== STRATEGY ===")
    dados = [64, 34, 25, 12, 22, 11, 90]
    sorter = Sorter(BubbleSort())

    for estrategia in [BubbleSort(), SelectionSort(), PythonSort()]:
        sorter.estrategia = estrategia
        resultado = sorter.executar(dados.copy())
        print(f"  {estrategia}: {resultado}")

    print("\n=== CHAIN OF RESPONSIBILITY ===")
    # Monta a cadeia
    validador1 = ValidarCamposObrigatorios(["nome", "email", "idade"])
    validador2 = ValidarTipos({"nome": str, "email": str, "idade": int})
    validador3 = ValidarFormatos()
    validador1.proximo(validador2).proximo(validador3)

    casos = [
        {"nome": "Ana Silva", "email": "ana@email.com", "idade": 25},  # OK
        {"nome": "Bob", "email": "invalido", "idade": 30},              # email inválido
        {"nome": "", "email": "ok@ok.com", "idade": 20},                # nome vazio
        {"nome": "Carlos", "email": "c@c.com", "idade": "trinta"},      # tipo errado
    ]

    for dados in casos:
        try:
            resultado = validador1.verificar(dados)
            print(f"  ✅ {dados['nome']!r} — válido!")
        except ValueError as e:
            print(f"  ❌ {dados.get('nome')!r} — {e}")
