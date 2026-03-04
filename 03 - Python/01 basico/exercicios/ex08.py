# ============================================================
# EXERCÍCIO 08 — Organizar Arquivos com pathlib
# Nível: Básico
# Tema: os e pathlib — navegação e operações de sistema
# ============================================================
#
# Crie um organizador de arquivos que analisa uma pasta e
# move arquivos para subpastas por tipo/extensão.
#
# REQUISITOS:
# 1. Função listar_pasta(caminho) → retorna dict com:
#    - "total": total de arquivos
#    - "extensoes": Counter com frequência de cada extensão
#    - "maior": nome do maior arquivo (em bytes)
#
# 2. Função criar_estrutura(base) → cria as pastas:
#    base/imagens, base/documentos, base/codigos, base/outros
#
# 3. Função classificar_arquivo(nome) → retorna a subpasta destino:
#    - .jpg, .png, .gif → "imagens"
#    - .pdf, .docx, .txt → "documentos"
#    - .py, .js, .html → "codigos"
#    - qualquer outro → "outros"
#
# 4. Função relatorio_pasta(caminho) → imprime um relatório
#    formatado da pasta (use as funções anteriores)
#
# RESULTADO ESPERADO:
# >>> classificar_arquivo("foto.jpg")
# 'imagens'
# >>> classificar_arquivo("script.py")
# 'codigos'
# >>> classificar_arquivo("dados.xlsx")
# 'outros'
#
# 💡 Dicas:
#   - from pathlib import Path
#   - Path(caminho).iterdir() — itera os arquivos
#   - arquivo.stat().st_size — tamanho em bytes
#   - arquivo.suffix — extensão (ex: ".py")
#   - arquivo.is_file() — verifica se é arquivo (não pasta)
# ============================================================

from pathlib import Path
from collections import Counter


def listar_pasta(caminho: str) -> dict:
    # SEU CÓDIGO AQUI
    pass


def criar_estrutura(base: str):
    # SEU CÓDIGO AQUI
    pass


def classificar_arquivo(nome: str) -> str:
    # SEU CÓDIGO AQUI
    pass


def relatorio_pasta(caminho: str):
    # SEU CÓDIGO AQUI
    pass


# ─── Teste seu código ───
if __name__ == "__main__":
    print("=== Classificador de Arquivos ===\n")

    # Testando classificar_arquivo
    testes = [
        "foto.jpg", "relatorio.pdf", "script.py",
        "musica.mp3", "index.html", "dados.xlsx"
    ]
    for arquivo in testes:
        print(f"  {arquivo:20} → {classificar_arquivo(arquivo)}")

    # Criar estrutura no diretório atual
    from pathlib import Path
    pasta_teste = Path("pasta_teste")
    pasta_teste.mkdir(exist_ok=True)

    # Criar arquivos de teste
    for nome in ["foto.png", "doc.pdf", "script.py", "video.mp4"]:
        (pasta_teste / nome).write_text("conteúdo teste")

    # Gerar relatório
    print("\n")
    relatorio_pasta(str(pasta_teste))
