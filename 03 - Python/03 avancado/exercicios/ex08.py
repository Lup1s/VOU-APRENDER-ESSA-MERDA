# ============================================================
# EXERCÍCIO 08 — asyncio: Programação Assíncrona
# Nível: Avançado
# Tema: async/await, asyncio.gather, tasks, timeouts
# ============================================================
#
# Crie um sistema de tarefas assíncronas simulando operações I/O.
#
# REQUISITOS:
# 1. Função simular_requisicao(url, demora) — corrotina que
#    simula uma chamada HTTP aguardando 'demora' segundos
#    Retorna {"url": url, "status": 200, "dados": "..."}
#
# 2. Função buscar_em_paralelo(urls) — busca todas as URLs
#    simultaneamente com asyncio.gather
#    Retorna lista de resultados + tempo total
#
# 3. Função com_timeout(coro, segundos) — executa uma corrotina
#    com timeout, retorna None se expirar
#
# 4. Classe FilaTarefas — gerenciador assíncrono de tarefas:
#    - adicionar(nome, coro) — adiciona tarefa à fila
#    - executar_tudo() — executa todas em paralelo
#    - executar_sequencial() — executa uma por vez
#    - status() — imprime o status de cada tarefa
#
# 5. async def pipeline_async(*etapas) — executa as etapas
#    em sequência, passando o resultado de uma para a próxima
#
# RESULTADO ESPERADO:
# Em sequência:  ~3.0s (3 requisições de 1s cada)
# Em paralelo:   ~1.0s (todas ao mesmo tempo!)
#
# 💡 Dicas:
#   - import asyncio
#   - await asyncio.sleep(n) — pausa sem bloquear (simula I/O)
#   - asyncio.gather(*coros) — executa em paralelo
#   - asyncio.wait_for(coro, timeout=n) — com timeout
#   - asyncio.run(main()) — ponto de entrada do programa async
# ============================================================

import asyncio
import time
from typing import List, Tuple, Coroutine, Any


async def simular_requisicao(url: str, demora: float = 1.0) -> dict:
    """Simula uma requisição HTTP com tempo de resposta variável."""
    # SEU CÓDIGO AQUI
    pass


async def buscar_em_paralelo(urls: List[str]) -> Tuple[List[dict], float]:
    """Retorna (resultados, tempo_total)."""
    # SEU CÓDIGO AQUI
    pass


async def com_timeout(coro: Coroutine, segundos: float) -> Any | None:
    """Executa coro com timeout. Retorna None se timeout expirar."""
    # SEU CÓDIGO AQUI — use asyncio.wait_for + asyncio.TimeoutError
    pass


class FilaTarefas:
    def __init__(self):
        self._tarefas: List[Tuple[str, Coroutine]] = []
        self._resultados: dict = {}

    def adicionar(self, nome: str, coro: Coroutine):
        # SEU CÓDIGO AQUI
        pass

    async def executar_tudo(self):
        """Executa todas as tarefas em PARALELO."""
        # SEU CÓDIGO AQUI
        pass

    async def executar_sequencial(self):
        """Executa todas as tarefas em SEQUÊNCIA."""
        # SEU CÓDIGO AQUI
        pass

    def status(self):
        if not self._resultados:
            print("  Nenhuma tarefa executada ainda.")
            return
        for nome, resultado in self._resultados.items():
            print(f"  ✅ {nome}: {resultado}")


async def pipeline_async(*etapas) -> Any:
    """
    Executa etapas em sequência.
    Cada etapa é uma função assíncrona que recebe o resultado anterior.
    """
    # SEU CÓDIGO AQUI
    pass


# ─── Testes ───────────────────────────────────────────────────

async def main():
    print("=== Requisição Individual ===")
    resultado = await simular_requisicao("api.exemplo.com/users", 0.5)
    print(f"  Resultado: {resultado}")

    print("\n=== Sequencial vs Paralelo ===")
    urls = [
        "api.com/dados/1",
        "api.com/dados/2",
        "api.com/dados/3",
        "api.com/dados/4",
    ]

    # Sequencial
    t0 = time.time()
    for url in urls:
        await simular_requisicao(url, 0.5)
    t_seq = time.time() - t0
    print(f"  Sequencial: {t_seq:.2f}s")

    # Paralelo
    resultados, t_par = await buscar_em_paralelo(
        [(url, 0.5) for url in urls]
    )
    print(f"  Paralelo:   {t_par:.2f}s")
    print(f"  Speedup:    {t_seq / t_par:.1f}x")

    print("\n=== Timeout ===")
    r1 = await com_timeout(simular_requisicao("rapida.com", 0.1), segundos=1.0)
    print(f"  Rápida (ok): {r1 is not None}")

    r2 = await com_timeout(simular_requisicao("lenta.com", 2.0), segundos=0.5)
    print(f"  Lenta (timeout): {r2 is None}")

    print("\n=== Fila de Tarefas ===")
    fila = FilaTarefas()
    fila.adicionar("Usuários",    simular_requisicao("api/users", 0.3))
    fila.adicionar("Produtos",    simular_requisicao("api/products", 0.4))
    fila.adicionar("Pedidos",     simular_requisicao("api/orders", 0.2))
    fila.adicionar("Relatórios",  simular_requisicao("api/reports", 0.5))

    print("  Paralelo:")
    t0 = time.time()
    await fila.executar_tudo()
    print(f"  Tempo: {time.time() - t0:.2f}s")
    fila.status()

    print("\n=== Pipeline Assíncrono ===")
    async def buscar(id: int) -> dict:
        await asyncio.sleep(0.1)
        return {"id": id, "nome": f"Usuario{id}", "pontos": id * 10}

    async def calcular_nivel(usuario: dict) -> dict:
        await asyncio.sleep(0.1)
        nivel = "Ouro" if usuario["pontos"] >= 50 else "Prata"
        return {**usuario, "nivel": nivel}

    async def formatar(usuario: dict) -> str:
        await asyncio.sleep(0.05)
        return f"{usuario['nome']} [{usuario['nivel']}] — {usuario['pontos']} pts"

    resultado = await pipeline_async(
        lambda _: buscar(7),
        calcular_nivel,
        formatar,
    )
    print(f"  Resultado: {resultado}")


if __name__ == "__main__":
    asyncio.run(main())
