# ============================================================
# EXERCÍCIO 03 — Exceções Customizadas para Validação
# Nível: Intermediário
# Tema: Criar e usar exceções customizadas com hierarquia
# ============================================================
#
# Crie um sistema de validação de formulário com exceções
# customizadas.
#
# REQUISITOS:
#
# ── Hierarquia de Exceções ─────────────────────────────────
# ValidacaoError (base)
#   ├── CampoObrigatorioError(campo)
#   ├── FormatoInvalidoError(campo, esperado, recebido)
#   └── ValorForaDeFaixaError(campo, minimo, maximo, recebido)
#
# Cada exceção deve:
#   - Ter uma mensagem clara e informativa
#   - Guardar os detalhes nos atributos para acesso programático
#
# ── Funções de Validação ───────────────────────────────────
# validar_nome(valor) → sem espaços extras, min 2 chars, max 100
# validar_email(valor) → deve ter "@" e "." após o "@"
# validar_idade(valor) → deve ser inteiro entre 0 e 150
# validar_cpf(valor) → formato "000.000.000-00"
# validar_formulario(dados) → recebe dict e valida todos os campos
#   Retorna list de exceções encontradas (não para na primeira!)
#
# RESULTADO ESPERADO:
# >>> validar_nome("")
# CampoObrigatorioError: O campo 'nome' é obrigatório.
# >>> validar_idade(200)
# ValorForaDeFaixaError: 'idade' deve estar entre 0 e 150 (recebido: 200)
#
# 💡 Dicas:
#   - super().__init__(mensagem_formatada) no __init__ de cada exceção
#   - Em validar_formulario, use try/except para CADA campo
#     e colete todos os erros em uma lista
# ============================================================


class ValidacaoError(Exception):
    """Exceção base para erros de validação."""
    pass


class CampoObrigatorioError(ValidacaoError):
    def __init__(self, campo: str):
        # SEU CÓDIGO AQUI
        pass


class FormatoInvalidoError(ValidacaoError):
    def __init__(self, campo: str, esperado: str, recebido: str):
        # SEU CÓDIGO AQUI
        pass


class ValorForaDeFaixaError(ValidacaoError):
    def __init__(self, campo: str, minimo, maximo, recebido):
        # SEU CÓDIGO AQUI
        pass


def validar_nome(valor: str) -> str:
    # SEU CÓDIGO AQUI
    pass


def validar_email(valor: str) -> str:
    # SEU CÓDIGO AQUI
    pass


def validar_idade(valor) -> int:
    # SEU CÓDIGO AQUI
    pass


def validar_cpf(valor: str) -> str:
    # SEU CÓDIGO AQUI — valide apenas o FORMATO, não o dígito verificador
    pass


def validar_formulario(dados: dict) -> list:
    """Valida todos os campos e retorna lista de erros encontrados."""
    # SEU CÓDIGO AQUI
    pass


# ─── Teste seu código ───
if __name__ == "__main__":
    print("=== Testes Individuais ===\n")

    # Testes de nome
    casos_nome = ["", "A", "Ana Silva", "   ", "Pedro de Alcântara João"]
    for v in casos_nome:
        try:
            print(f"validar_nome({v!r:20}) → '{validar_nome(v)}'")
        except ValidacaoError as e:
            print(f"validar_nome({v!r:20}) → ❌ {e}")

    print()
    # Testes de email
    casos_email = ["", "invalido", "sem_arroba.com", "ok@email.com"]
    for v in casos_email:
        try:
            print(f"validar_email({v!r:25}) → '{validar_email(v)}'")
        except ValidacaoError as e:
            print(f"validar_email({v!r:25}) → ❌ {e}")

    print()
    # Teste de formulário completo
    print("=== Validação de Formulário ===\n")
    form = {
        "nome": "",
        "email": "email_invalido",
        "idade": 200,
        "cpf": "12345678901",
    }
    erros = validar_formulario(form)
    if erros:
        print(f"Encontrados {len(erros)} erros:")
        for erro in erros:
            print(f"  [{type(erro).__name__}] {erro}")
    else:
        print("Formulário válido!")

    print()
    form_ok = {
        "nome": "Ana Silva",
        "email": "ana@email.com",
        "idade": 25,
        "cpf": "123.456.789-00",
    }
    erros = validar_formulario(form_ok)
    print(f"Formulário válido: {len(erros) == 0}")
