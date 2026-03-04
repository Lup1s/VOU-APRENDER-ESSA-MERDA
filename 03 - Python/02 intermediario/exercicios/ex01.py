# ============================================================
# EXERCÍCIO 01 — ContaBancaria com @property
# Nível: Intermediário
# Tema: Encapsulamento, @property, getters e setters
# ============================================================
#
# Crie uma classe ContaBancaria com encapsulamento completo.
#
# REQUISITOS:
# 1. Atributos privados: __titular, __saldo, __limite
#    - Atributo protegido: _banco (string fixa "BancoPy")
#    - Atributo público: numero_conta (gerado automaticamente)
#
# 2. @property saldo → retorna __saldo
#    @property titular → retorna __titular
#    @property limite → retorna __limite
#    @limite.setter → valida e define novo limite (mínimo 0)
#
# 3. Método depositar(valor) → valida valor > 0 e adiciona ao saldo
#
# 4. Método sacar(valor) → valida:
#    - valor > 0
#    - saldo + limite >= valor (pode usar o limite!)
#    Se OK, deduz do saldo (pode ficar negativo até o limite)
#
# 5. Método transferir(destino, valor) → saca daqui e deposita lá
#
# 6. Método extrato() → imprime informações formatadas da conta
#
# RESULTADO ESPERADO:
# >>> c = ContaBancaria("Ana", 1000.0, limite=500.0)
# >>> c.saldo
# 1000.0
# >>> c.sacar(1400)   # usa R$400 de limite
# >>> c.saldo
# -400.0
# >>> c.sacar(200)    # só tem 100 de limite restante!
# ValueError: Saldo insuficiente (disponível: R$100.00)
#
# 💡 Dicas:
#   - Atributo privado __x se torna _ClassName__x fora da classe
#   - Use um contador de classe para gerar numero_conta
#   - No sacar, o disponível = saldo + limite
# ============================================================

class ContaBancaria:
    _contador = 0
    _banco = "BancoPy"

    def __init__(self, titular: str, saldo_inicial: float = 0.0, limite: float = 0.0):
        # SEU CÓDIGO AQUI
        pass

    @property
    def saldo(self) -> float:
        # SEU CÓDIGO AQUI
        pass

    @property
    def titular(self) -> str:
        # SEU CÓDIGO AQUI
        pass

    @property
    def limite(self) -> float:
        # SEU CÓDIGO AQUI
        pass

    @limite.setter
    def limite(self, valor: float):
        # SEU CÓDIGO AQUI
        pass

    def depositar(self, valor: float):
        # SEU CÓDIGO AQUI
        pass

    def sacar(self, valor: float):
        # SEU CÓDIGO AQUI
        pass

    def transferir(self, destino: "ContaBancaria", valor: float):
        # SEU CÓDIGO AQUI
        pass

    def extrato(self):
        # SEU CÓDIGO AQUI
        pass


# ─── Teste seu código ───
if __name__ == "__main__":
    c1 = ContaBancaria("Ana Silva", 2000.0, limite=500.0)
    c2 = ContaBancaria("Bob Santos", 500.0)

    print(f"Conta {c1.numero_conta} — Titular: {c1.titular}")

    c1.depositar(300)
    c1.sacar(500)
    c1.transferir(c2, 800)

    print(f"\nExtrato de {c1.titular}:")
    c1.extrato()
    print(f"\nExtrato de {c2.titular}:")
    c2.extrato()

    # Testando limite
    try:
        c2.sacar(10000)
    except ValueError as e:
        print(f"\nErro esperado: {e}")

    # Testando setter de limite
    c1.limite = 1000
    print(f"\nNovo limite de {c1.titular}: R$ {c1.limite:.2f}")
