# ============================================================
# EXERCÍCIO 04 — Expressões Regulares com re
# Nível: Avançado
# Tema: re.search, findall, sub, compile, grupos de captura
# ============================================================
#
# Crie um extrator e validador de dados usando regex.
#
# REQUISITOS:
# 1. extrair_emails(texto) — retorna lista de emails válidos
#
# 2. extrair_telefones(texto) — retorna lista de telefones
#    Formatos aceitos: (11)99999-9999, 11 99999-9999, 11999999999
#
# 3. validar_cpf_formato(cpf) — valida APENAS o formato "000.000.000-00"
#    (não valida dígito verificador)
#
# 4. extrair_urls(texto) — encontra URLs http/https
#
# 5. limpar_html(texto) — remove todas as tags HTML
#
# 6. extrair_datas(texto) — encontra datas nos formatos:
#    DD/MM/AAAA, DD-MM-AAAA, AAAA-MM-DD
#    Retorna lista de tuplas (dia, mes, ano) como strings
#
# 7. substituir_censura(texto, palavras) — substitui as palavras
#    da lista por "***" (case-insensitive)
#
# 8. analisar_log(linha_log) — extrai de uma linha de log:
#    data, nivel (INFO/ERROR/WARNING), mensagem
#    Formato: "2025-06-25 10:30:45 [ERROR] Mensagem aqui"
#
# RESULTADO ESPERADO:
# >>> extrair_emails("Contato: ana@email.com e bob@empresa.com.br")
# ['ana@email.com', 'bob@empresa.com.br']
# >>> limpar_html("<p>Olá <b>mundo</b>!</p>")
# 'Olá mundo!'
#
# 💡 Dicas:
#   - re.compile(padrão, re.IGNORECASE) para case-insensitive
#   - re.VERBOSE permite comentar o regex com #
#   - Grupos de captura: (padrão) — acesse com .groups()
#   - re.sub(padrão, repl, texto) para substituição
#   - Para email: [\w.+-]+@[\w-]+\.[a-zA-Z]{2,}
# ============================================================

import re
from typing import List, Tuple, Optional


def extrair_emails(texto: str) -> List[str]:
    # SEU CÓDIGO AQUI
    pass


def extrair_telefones(texto: str) -> List[str]:
    # SEU CÓDIGO AQUI
    pass


def validar_cpf_formato(cpf: str) -> bool:
    # SEU CÓDIGO AQUI
    pass


def extrair_urls(texto: str) -> List[str]:
    # SEU CÓDIGO AQUI
    pass


def limpar_html(texto: str) -> str:
    # SEU CÓDIGO AQUI — remove tudo entre < e >
    pass


def extrair_datas(texto: str) -> List[Tuple[str, str, str]]:
    """Retorna lista de tuplas (dia, mes, ano)."""
    # SEU CÓDIGO AQUI — use grupos de captura
    pass


def substituir_censura(texto: str, palavras: List[str]) -> str:
    # SEU CÓDIGO AQUI — use re.sub com re.IGNORECASE
    pass


def analisar_log(linha: str) -> Optional[dict]:
    """
    Parseia uma linha no formato:
    "2025-06-25 10:30:45 [ERROR] Mensagem aqui"
    Retorna None se não for um formato válido.
    """
    # SEU CÓDIGO AQUI
    pass


# ─── Teste seu código ───
if __name__ == "__main__":
    print("=== Extrair Emails ===")
    texto_emails = """
    Contato suporte: suporte@empresa.com.br
    RH: rh@empresa.com, ti@empresa.com
    Email inválido: não-é-email, @semdominio, semdominio.com
    Pessoal: joao.silva+spam@gmail.com
    """
    emails = extrair_emails(texto_emails)
    print(f"Encontrados {len(emails)}: {emails}")

    print("\n=== Extrair Telefones ===")
    texto_fones = """
    Ligue: (11) 99999-8888 ou 21 98765-4321
    Fixo: 11 3333-4444
    Celular: 11987654321
    """
    fones = extrair_telefones(texto_fones)
    print(f"Encontrados {len(fones)}: {fones}")

    print("\n=== Validar CPF ===")
    cpfs = ["123.456.789-09", "12345678909", "123.456.789-9", "000.000.000-00"]
    for cpf in cpfs:
        print(f"  {cpf:20} → {validar_cpf_formato(cpf)}")

    print("\n=== Extrair URLs ===")
    texto_urls = "Visite https://google.com e http://github.com/user/repo"
    print(extrair_urls(texto_urls))

    print("\n=== Limpar HTML ===")
    html = "<h1>Título</h1><p>Parágrafo com <b>negrito</b> e <i>itálico</i>.</p>"
    print(limpar_html(html))

    print("\n=== Extrair Datas ===")
    texto_datas = "Nascimento: 15/06/1995, Admissão: 2022-03-20, Vencimento: 31-12-2025"
    datas = extrair_datas(texto_datas)
    for dia, mes, ano in datas:
        print(f"  {dia}/{mes}/{ano}")

    print("\n=== Censura ===")
    texto = "Python é incrível mas PHP e Java também existem"
    censurado = substituir_censura(texto, ["PHP", "Java"])
    print(censurado)

    print("\n=== Analisar Log ===")
    linhas = [
        "2025-06-25 10:30:45 [ERROR] Conexão recusada pelo servidor",
        "2025-06-25 10:31:00 [INFO] Sistema iniciado com sucesso",
        "2025-06-25 10:31:15 [WARNING] Memória acima de 80%",
        "Linha inválida sem formato",
    ]
    for linha in linhas:
        resultado = analisar_log(linha)
        if resultado:
            print(f"  [{resultado['nivel']}] {resultado['data']} — {resultado['mensagem']}")
        else:
            print(f"  INVÁLIDO: {linha}")
