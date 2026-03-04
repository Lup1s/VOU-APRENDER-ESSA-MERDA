# ============================================================
# EXERCÍCIO 10 — Arquitetura em Camadas
# Nível: Avançado
# Tema: Models, Services, Repositories, separação de responsabilidades
# ============================================================
#
# Implemente um sistema de gerenciamento de tarefas (TODO)
# seguindo arquitetura em camadas:
#
#   ┌─────────────────────────────────────────┐
#   │          main.py (ponto de entrada)      │
#   └──────────────────┬──────────────────────┘
#                      │
#   ┌──────────────────▼──────────────────────┐
#   │   Service (regras de negócio)           │
#   │   TarefaService                         │
#   └──────────────────┬──────────────────────┘
#                      │
#   ┌──────────────────▼──────────────────────┐
#   │   Repository (acesso a dados)           │
#   │   TarefaRepository (JSON)               │
#   └──────────────────┬──────────────────────┘
#                      │
#   ┌──────────────────▼──────────────────────┐
#   │   Model (entidades de domínio)          │
#   │   Tarefa, Prioridade, Status            │
#   └─────────────────────────────────────────┘
#
# REQUISITOS:
#
# ── Model ─────────────────────────────────────────────────
# - Enum Prioridade: BAIXA=1, MEDIA=2, ALTA=3, URGENTE=4
# - Enum Status: PENDENTE, EM_PROGRESSO, CONCLUIDA, CANCELADA
# - @dataclass Tarefa: id, titulo, descricao, prioridade,
#   status, criada_em, prazo (Optional[date])
#
# ── Repository ────────────────────────────────────────────
# - TarefaRepository: CRUD em JSON
# - salvar(tarefa), buscar(id), listar(), deletar(id)
# - Persistência transparente (carregar no init, salvar após cada mudança)
#
# ── Service ───────────────────────────────────────────────
# - TarefaService: usa o repository, contém as regras de negócio
# - criar_tarefa(titulo, desc, prioridade, prazo)
# - concluir(id) — muda status para CONCLUIDA
# - cancelar(id) — muda status para CANCELADA
# - iniciar(id) — muda status para EM_PROGRESSO
# - listar_pendentes() — retorna tarefas PENDENTE ou EM_PROGRESSO
# - listar_atrasadas() — prazo < hoje e não concluída/cancelada
# - estatisticas() — dict com contagens por status e prioridade
#
# 💡 Dicas:
#   - from enum import Enum
#   - from dataclasses import dataclass, field
#   - Cada camada só conhece a camada imediatamente abaixo
#   - Service NÃO acessa JSON diretamente
#   - Repository NÃO tem regras de negócio
# ============================================================

import json
from abc import ABC, abstractmethod
from dataclasses import dataclass, field, asdict
from datetime import date, datetime
from enum import Enum
from pathlib import Path
from typing import List, Optional


# ═══════════════════════════════════════════════════════════
# CAMADA MODEL
# ═══════════════════════════════════════════════════════════

class Prioridade(Enum):
    # SEU CÓDIGO AQUI
    pass


class Status(Enum):
    # SEU CÓDIGO AQUI
    pass


@dataclass
class Tarefa:
    id: int
    titulo: str
    descricao: str
    prioridade: Prioridade
    status: Status = field(default=None)  # SEU CÓDIGO AQUI — default correto
    criada_em: datetime = field(default_factory=datetime.now)
    prazo: Optional[date] = None

    def __post_init__(self):
        # SEU CÓDIGO AQUI — inicializa status se None
        pass

    def esta_atrasada(self) -> bool:
        # SEU CÓDIGO AQUI
        pass

    def to_dict(self) -> dict:
        # SEU CÓDIGO AQUI — serialize incluindo enum.value e datas como string
        pass

    @classmethod
    def from_dict(cls, dados: dict) -> "Tarefa":
        # SEU CÓDIGO AQUI — deserialize
        pass


# ═══════════════════════════════════════════════════════════
# CAMADA REPOSITORY
# ═══════════════════════════════════════════════════════════

class ITarefaRepository(ABC):
    @abstractmethod
    def salvar(self, tarefa: Tarefa) -> Tarefa: ...

    @abstractmethod
    def buscar(self, id: int) -> Optional[Tarefa]: ...

    @abstractmethod
    def listar(self) -> List[Tarefa]: ...

    @abstractmethod
    def deletar(self, id: int) -> bool: ...


class TarefaRepositoryJSON(ITarefaRepository):
    ARQUIVO = "tarefas.json"

    def __init__(self):
        self._tarefas: dict[int, Tarefa] = {}
        self._proximo_id = 1
        self._carregar()

    def salvar(self, tarefa: Tarefa) -> Tarefa:
        # SEU CÓDIGO AQUI — se id=0 ou None, atribui novo id
        pass

    def buscar(self, id: int) -> Optional[Tarefa]:
        # SEU CÓDIGO AQUI
        pass

    def listar(self) -> List[Tarefa]:
        # SEU CÓDIGO AQUI
        pass

    def deletar(self, id: int) -> bool:
        # SEU CÓDIGO AQUI
        pass

    def _salvar_arquivo(self):
        # SEU CÓDIGO AQUI
        pass

    def _carregar(self):
        # SEU CÓDIGO AQUI
        pass


# ═══════════════════════════════════════════════════════════
# CAMADA SERVICE
# ═══════════════════════════════════════════════════════════

class TarefaService:
    def __init__(self, repository: ITarefaRepository):
        self._repo = repository

    def criar_tarefa(self, titulo: str, descricao: str = "",
                     prioridade: Prioridade = None,
                     prazo: Optional[date] = None) -> Tarefa:
        # SEU CÓDIGO AQUI — default prioridade = MEDIA
        pass

    def concluir(self, id: int) -> Tarefa:
        # SEU CÓDIGO AQUI
        pass

    def cancelar(self, id: int) -> Tarefa:
        # SEU CÓDIGO AQUI
        pass

    def iniciar(self, id: int) -> Tarefa:
        # SEU CÓDIGO AQUI
        pass

    def listar_pendentes(self) -> List[Tarefa]:
        # SEU CÓDIGO AQUI
        pass

    def listar_atrasadas(self) -> List[Tarefa]:
        # SEU CÓDIGO AQUI
        pass

    def estatisticas(self) -> dict:
        # SEU CÓDIGO AQUI
        pass


# ─── Ponto de entrada ─────────────────────────────────────────
if __name__ == "__main__":
    from datetime import timedelta

    repo    = TarefaRepositoryJSON()
    service = TarefaService(repo)

    print("=== Criando Tarefas ===")
    t1 = service.criar_tarefa("Estudar Python Avançado",
                               "Completar todos os exercícios",
                               Prioridade.ALTA,
                               date.today() + timedelta(days=7))

    t2 = service.criar_tarefa("Fazer exercício físico",
                               "30 minutos de caminhada",
                               Prioridade.MEDIA,
                               date.today() + timedelta(days=1))

    t3 = service.criar_tarefa("Pagar contas",
                               "Boletos do mês",
                               Prioridade.URGENTE,
                               date.today() - timedelta(days=1))  # atrasado!

    t4 = service.criar_tarefa("Ler livro",
                               "Capítulo 5 de Fluent Python",
                               Prioridade.BAIXA)

    print(f"Criadas {len(repo.listar())} tarefas.\n")

    print("=== Mudando Status ===")
    service.iniciar(t1.id)
    service.concluir(t2.id)
    print(f"T1 iniciada: {repo.buscar(t1.id).status}")
    print(f"T2 concluída: {repo.buscar(t2.id).status}")

    print("\n=== Pendentes ===")
    for t in service.listar_pendentes():
        prioridade = t.prioridade.name
        print(f"  [{prioridade}] {t.titulo}")

    print("\n=== Atrasadas ===")
    for t in service.listar_atrasadas():
        print(f"  ⚠️  {t.titulo} (prazo: {t.prazo})")

    print("\n=== Estatísticas ===")
    stats = service.estatisticas()
    print("  Por status:")
    for status, qtd in stats.get("por_status", {}).items():
        print(f"    {status}: {qtd}")
    print("  Por prioridade:")
    for prio, qtd in stats.get("por_prioridade", {}).items():
        print(f"    {prio}: {qtd}")
