# ============================================================
# EXERCÍCIO 09 — Ambiente Python: venv, pip, pyproject.toml
# Nível: Avançado
# Tema: Gerenciamento de ambiente e dependências
# ============================================================
#
# Este exercício é diferente dos outros — envolve comandos
# no terminal e criação de arquivos de configuração.
# Siga as etapas na ordem indicada.
#
# ── ETAPA 1: Criar e ativar ambiente virtual ──────────────
# Execute no terminal (dentro da pasta do projeto):
#
# Windows:
#   python -m venv .venv
#   .venv\Scripts\activate
#
# Linux/macOS:
#   python -m venv .venv
#   source .venv/bin/activate
#
# Verificar ativação:
#   which python    (Linux) ou where python (Windows)
#   → deve apontar para .venv
#
# ── ETAPA 2: Instalar pacotes ─────────────────────────────
# Com o ambiente ativado:
#   pip install requests rich httpx
#   pip install --dev pytest black mypy
#
# Verificar:
#   pip list
#   pip show requests
#
# ── ETAPA 3: Gerar requirements.txt ──────────────────────
#   pip freeze > requirements.txt
#   cat requirements.txt   (Linux) ou type requirements.txt (Windows)
#
# ── ETAPA 4: Criar pyproject.toml ────────────────────────
# Crie o arquivo pyproject.toml abaixo (complete as partes indicadas).
#
# ── ETAPA 5: Usar o pacote instalado ─────────────────────
# Implemente as funções abaixo usando os pacotes instalados.
#
# 💡 Dica: Se os pacotes não estiverem disponíveis no ambiente atual,
#    use pip install requests rich para instalá-los.
# ============================================================

# ─── pyproject.toml (crie na raiz do projeto) ────────────────
# Conteúdo do arquivo a ser criado manualmente:
PYPROJECT_TOML_CONTEUDO = """
[project]
name = "meu-projeto-python"
version = "0.1.0"
description = "Projeto de aprendizado Python"
readme = "README.md"
requires-python = ">=3.10"
# SEU CÓDIGO AQUI — adicione as dependências reais do projeto
dependencies = [
    # "requests>=2.28",
    # "rich>=12.0",
]

[project.optional-dependencies]
dev = [
    # "pytest>=7.0",
    # "black>=22.0",
    # "mypy>=1.0",
]

[tool.black]
line-length = 88
target-version = ["py310", "py311", "py312"]

[tool.mypy]
python_version = "3.10"
strict = true

[tool.pytest.ini_options]
testpaths = ["tests"]
verbose = true
"""


# ─── Funções usando pacotes ───────────────────────────────────

def verificar_ambiente():
    """Mostra informações sobre o ambiente Python atual."""
    import sys
    import platform

    print("=== Informações do Ambiente ===")
    print(f"  Python: {sys.version}")
    print(f"  Plataforma: {platform.system()} {platform.version()}")
    print(f"  Executável: {sys.executable}")
    print(f"  Caminho: {sys.path[:3]}...")


def listar_pacotes_instalados():
    """Lista os pacotes instalados no ambiente atual."""
    import subprocess
    resultado = subprocess.run(
        ["pip", "list", "--format=columns"],
        capture_output=True,
        text=True
    )
    print("=== Pacotes Instalados ===")
    linhas = resultado.stdout.strip().split("\n")
    for linha in linhas[:20]:  # primeiros 20
        print(f"  {linha}")
    if len(linhas) > 20:
        print(f"  ... e mais {len(linhas) - 20} pacotes")


def gerar_requirements():
    """Gera o conteúdo de requirements.txt."""
    import subprocess
    resultado = subprocess.run(
        ["pip", "freeze"],
        capture_output=True,
        text=True
    )
    with open("requirements_gerado.txt", "w") as f:
        f.write(resultado.stdout)
    linhas = resultado.stdout.strip().split("\n")
    print(f"requirements.txt gerado com {len(linhas)} dependências.")
    return resultado.stdout


def criar_pyproject():
    """Cria o arquivo pyproject.toml no diretório atual."""
    with open("pyproject.toml", "w") as f:
        f.write(PYPROJECT_TOML_CONTEUDO.strip())
    print("✅ pyproject.toml criado!")


def testar_imports():
    """Testa quais dos pacotes comuns estão disponíveis."""
    pacotes = [
        ("requests",  "requests"),
        ("rich",      "rich"),
        ("httpx",     "httpx"),
        ("pytest",    "pytest"),
        ("black",     "black"),
        ("mypy",      "mypy"),
    ]
    print("=== Disponibilidade de Pacotes ===")
    for nome, modulo in pacotes:
        try:
            __import__(modulo)
            print(f"  ✅ {nome}")
        except ImportError:
            print(f"  ❌ {nome} (não instalado)")


# ─── Exercício de código ──────────────────────────────────────

def fazer_requisicao_http(url: str) -> dict:
    """
    Faz uma requisição HTTP GET para a URL e retorna o JSON.
    USE o pacote 'requests' para isso.
    Se 'requests' não estiver instalado, instale-o com:
      pip install requests
    """
    # SEU CÓDIGO AQUI
    # import requests
    # response = requests.get(url, timeout=10)
    # response.raise_for_status()
    # return response.json()
    pass


# ─── Execução ─────────────────────────────────────────────────
if __name__ == "__main__":
    verificar_ambiente()
    print()
    listar_pacotes_instalados()
    print()
    testar_imports()
    print()
    criar_pyproject()
    print()
    gerar_requirements()

    print("\n=== Teste de Requisição HTTP ===")
    try:
        dados = fazer_requisicao_http("https://jsonplaceholder.typicode.com/todos/1")
        if dados:
            print(f"  Título: {dados.get('title')}")
            print(f"  Concluído: {dados.get('completed')}")
    except Exception as e:
        print(f"  Erro: {e}")
