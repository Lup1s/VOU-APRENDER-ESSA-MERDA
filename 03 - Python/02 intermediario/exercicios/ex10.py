# ============================================================
# EXERCÍCIO 10 — Interface de Pagamento com ABCs
# Nível: Intermediário
# Tema: ABC, @abstractmethod, polimorfismo com interfaces
# ============================================================
#
# Crie um sistema de pagamentos usando classes abstratas.
#
# REQUISITOS:
# ── Classe Abstrata Pagamento ──────────────────────────────
# Atributos: valor, descricao, data_criacao (datetime.now())
# Métodos abstratos:
#   - processar() → realiza o pagamento, retorna bool (sucesso/falha)
#   - confirmar() → retorna string de confirmação
#   - cancelar() → cancela se possível
# Métodos concretos (já implementados na base):
#   - status_str() → retorna "Pago" ou "Pendente" com base em self._pago
#   - __str__() → formata as informações do pagamento
#
# ── Subclasses ────────────────────────────────────────────
# CartaoCredito(Pagamento):
#   - Atributos extras: numero_cartao (mostrar só 4 últimos), parcelas
#   - processar() → simula taxa de aprovação de 80% (use random)
#
# Pix(Pagamento):
#   - Atributos extras: chave_pix
#   - processar() → sempre aprovado! (instante)
#
# Boleto(Pagamento):
#   - Atributos extras: vencimento (date), codigo_barras (gerado)
#   - processar() → aprovado apenas se vencimento >= hoje
#   - cancelar() → sempre pode cancelar boleto
#
# RESULTADO ESPERADO:
# pagamentos = [CartaoCredito(...), Pix(...), Boleto(...)]
# for pag in pagamentos:
#     pag.processar()
#     print(pag)
#
# 💡 Dicas:
#   - from abc import ABC, abstractmethod
#   - import random — random.random() < 0.8 = "80% de chance"
#   - Para boleto: gerar código aleatório de 47 dígitos
#   - Use _pago: bool = False no __init__ da base para rastrear status
# ============================================================

from abc import ABC, abstractmethod
from datetime import datetime, date
import random


class Pagamento(ABC):
    def __init__(self, valor: float, descricao: str):
        # SEU CÓDIGO AQUI
        pass

    @abstractmethod
    def processar(self) -> bool:
        ...

    @abstractmethod
    def confirmar(self) -> str:
        ...

    @abstractmethod
    def cancelar(self) -> bool:
        ...

    def status_str(self) -> str:
        # SEU CÓDIGO AQUI — retorna "✅ Pago" ou "⏳ Pendente"
        pass

    def __str__(self) -> str:
        # SEU CÓDIGO AQUI
        pass


class CartaoCredito(Pagamento):
    def __init__(self, valor: float, descricao: str,
                 numero_cartao: str, parcelas: int = 1):
        # SEU CÓDIGO AQUI
        pass

    def processar(self) -> bool:
        # SEU CÓDIGO AQUI — 80% de aprovação
        pass

    def confirmar(self) -> str:
        # SEU CÓDIGO AQUI
        pass

    def cancelar(self) -> bool:
        # SEU CÓDIGO AQUI — pode cancelar se não foi processado
        pass


class Pix(Pagamento):
    def __init__(self, valor: float, descricao: str, chave_pix: str):
        # SEU CÓDIGO AQUI
        pass

    def processar(self) -> bool:
        # SEU CÓDIGO AQUI — sempre aprovado
        pass

    def confirmar(self) -> str:
        # SEU CÓDIGO AQUI
        pass

    def cancelar(self) -> bool:
        # SEU CÓDIGO AQUI — Pix não pode ser cancelado após confirmação
        pass


class Boleto(Pagamento):
    def __init__(self, valor: float, descricao: str, vencimento: date):
        # SEU CÓDIGO AQUI
        # Gere um código de barras: "".join([str(random.randint(0,9)) for _ in range(47)])
        pass

    def processar(self) -> bool:
        # SEU CÓDIGO AQUI — aprovado apenas se vencimento >= hoje
        pass

    def confirmar(self) -> str:
        # SEU CÓDIGO AQUI
        pass

    def cancelar(self) -> bool:
        # SEU CÓDIGO AQUI — boleto pode sempre ser cancelado
        pass


# ─── Teste seu código ───
if __name__ == "__main__":
    from datetime import timedelta

    pagamentos: list[Pagamento] = [
        CartaoCredito(299.90, "Assinatura Premium", "4532 1234 5678 9012", 3),
        CartaoCredito(1500.00, "Notebook", "5501 9876 5432 1000", 12),
        Pix(150.00, "Transferência para amigo", "11999998888"),
        Pix(50.00, "Reembolso", "cpf@cpf.com"),
        Boleto(799.90, "Compra online", date.today() + timedelta(days=3)),
        Boleto(199.00, "Conta vencida", date.today() - timedelta(days=5)),  # vencido!
    ]

    print("=== Processando Pagamentos ===\n")
    for pag in pagamentos:
        sucesso = pag.processar()
        print(pag)
        if sucesso:
            print(f"  {pag.confirmar()}")
        print()

    print("=== Sumário ===")
    pagos    = [p for p in pagamentos if p._pago]
    pendentes = [p for p in pagamentos if not p._pago]
    total_pago = sum(p.valor for p in pagos)
    print(f"Pagos:     {len(pagos)} — R$ {total_pago:.2f}")
    print(f"Pendentes: {len(pendentes)}")

    print("\n=== Tentando cancelar ===")
    for pag in pagamentos:
        resultado = pag.cancelar()
        tipo = type(pag).__name__
        print(f"  {tipo}: cancelamento = {resultado}")
