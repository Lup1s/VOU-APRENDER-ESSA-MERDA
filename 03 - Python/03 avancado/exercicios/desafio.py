# ============================================================
# DESAFIO FINAL — Sistema Completo de Gestão de Projetos
# Nível: Avançado
# Tema: TUDO — POO, patterns, async, testes, arquitetura
# ============================================================
#
# Crie um sistema de gerenciamento de projetos e tarefas
# que integra TODOS os conceitos aprendidos nos 3 níveis.
#
# ── FUNCIONALIDADES DO SISTEMA ────────────────────────────
#
# 1. MODELOS (dataclasses + enums):
#    - Usuario, Projeto, Tarefa, Comentario
#    - Status, Prioridade, Perfil (enum)
#
# 2. REPOSITÓRIOS (padrão Repository + JSON):
#    - UsuarioRepository
#    - ProjetoRepository
#    - Cada um com: salvar, buscar, listar, deletar
#
# 3. SERVICES (regras de negócio):
#    - UsuarioService: criar, autenticar (hash de senha), listar
#    - ProjetoService: criar, adicionar_membro, criar_tarefa,
#                     atribuir_tarefa, concluir_tarefa
#
# 4. OBSERVERS (notificações):
#    - EventBus singleton
#    - Eventos: "tarefa_criada", "tarefa_concluida", "membro_adicionado"
#    - NotificadorEmail (observer que "envia" emails simulados)
#    - RegistradorLog (observer que registra em arquivo)
#
# 5. TESTES (unittest):
#    - TestUsuarioService (mínimo 5 testes)
#    - TestProjetoService (mínimo 5 testes)
#    - Usar mocks para repositórios
#
# 6. CLI INTERATIVO (menu principal):
#    - Criar usuário / listar usuários
#    - Criar projeto / listar projetos
#    - Adicionar membro ao projeto
#    - Criar tarefa / listar tarefas / concluir tarefa
#    - Ver relatório do projeto
#    - Sair
#
# ── ESTRUTURA DO ARQUIVO ──────────────────────────────────
# 1. Enums e dataclasses (Models)
# 2. Repositórios
# 3. EventBus e Observers
# 4. Services
# 5. Testes
# 6. CLI
# 7. if __name__ == "__main__": (escolhe modo: cli ou testes)
#
# 💡 Dicas:
#   - Use hashlib.sha256 para hash de senha (sem bcrypt)
#   - O EventBus deve ser Singleton
#   - Cada service recebe o repository via injeção de dependência
#   - Os testes usam unittest.mock.MagicMock() como repository falso
#   - O menu CLI usa um loop while com try/except para erros de input
# ============================================================

import json
import hashlib
import unittest
from abc import ABC, abstractmethod
from collections import defaultdict
from dataclasses import dataclass, field
from datetime import date, datetime
from enum import Enum
from functools import wraps
from pathlib import Path
from typing import List, Optional, Callable
from unittest.mock import MagicMock


# ═══════════════════════════════════════════════════════════════
# 1. MODELOS
# ═══════════════════════════════════════════════════════════════

class Perfil(Enum):
    # SEU CÓDIGO AQUI: ADMIN, GERENTE, MEMBRO
    pass


class Status(Enum):
    # SEU CÓDIGO AQUI: PENDENTE, EM_PROGRESSO, CONCLUIDA, CANCELADA
    pass


class Prioridade(Enum):
    # SEU CÓDIGO AQUI: BAIXA=1, MEDIA=2, ALTA=3, URGENTE=4
    pass


@dataclass
class Usuario:
    id: int
    nome: str
    email: str
    senha_hash: str
    perfil: Perfil = field(default=None)  # SEU CÓDIGO: default = MEMBRO
    criado_em: datetime = field(default_factory=datetime.now)

    def __post_init__(self):
        # SEU CÓDIGO AQUI
        pass

    def to_dict(self) -> dict:
        # SEU CÓDIGO AQUI
        pass

    @classmethod
    def from_dict(cls, d: dict) -> "Usuario":
        # SEU CÓDIGO AQUI
        pass


@dataclass
class Tarefa:
    id: int
    titulo: str
    descricao: str
    prioridade: Prioridade
    projeto_id: int
    status: Status = field(default=None)
    responsavel_id: Optional[int] = None
    prazo: Optional[date] = None
    criada_em: datetime = field(default_factory=datetime.now)

    def __post_init__(self):
        # SEU CÓDIGO AQUI
        pass

    def to_dict(self) -> dict:
        # SEU CÓDIGO AQUI
        pass

    @classmethod
    def from_dict(cls, d: dict) -> "Tarefa":
        # SEU CÓDIGO AQUI
        pass


@dataclass
class Projeto:
    id: int
    nome: str
    descricao: str
    criador_id: int
    membros_ids: List[int] = field(default_factory=list)
    tarefas_ids: List[int] = field(default_factory=list)
    criado_em: datetime = field(default_factory=datetime.now)
    ativo: bool = True

    def to_dict(self) -> dict:
        # SEU CÓDIGO AQUI
        pass

    @classmethod
    def from_dict(cls, d: dict) -> "Projeto":
        # SEU CÓDIGO AQUI
        pass


# ═══════════════════════════════════════════════════════════════
# 2. REPOSITÓRIOS
# ═══════════════════════════════════════════════════════════════

class RepositorioBase(ABC):
    """Interface base para todos os repositórios."""

    @abstractmethod
    def salvar(self, entidade) -> object: ...

    @abstractmethod
    def buscar(self, id: int) -> Optional[object]: ...

    @abstractmethod
    def listar(self) -> List: ...

    @abstractmethod
    def deletar(self, id: int) -> bool: ...


class UsuarioRepository(RepositorioBase):
    ARQUIVO = "usuarios.json"

    def __init__(self):
        self._dados: dict[int, Usuario] = {}
        self._proximo_id = 1
        self._carregar()

    def salvar(self, usuario: Usuario) -> Usuario:
        # SEU CÓDIGO AQUI
        pass

    def buscar(self, id: int) -> Optional[Usuario]:
        # SEU CÓDIGO AQUI
        pass

    def buscar_por_email(self, email: str) -> Optional[Usuario]:
        # SEU CÓDIGO AQUI
        pass

    def listar(self) -> List[Usuario]:
        # SEU CÓDIGO AQUI
        pass

    def deletar(self, id: int) -> bool:
        # SEU CÓDIGO AQUI
        pass

    def _salvar_arquivo(self): ...
    def _carregar(self): ...


class ProjetoRepository(RepositorioBase):
    ARQUIVO = "projetos.json"

    def __init__(self):
        self._projetos: dict[int, Projeto] = {}
        self._tarefas: dict[int, Tarefa] = {}
        self._proximo_projeto_id = 1
        self._proximo_tarefa_id = 1
        self._carregar()

    def salvar(self, projeto: Projeto) -> Projeto:
        # SEU CÓDIGO AQUI
        pass

    def buscar(self, id: int) -> Optional[Projeto]:
        # SEU CÓDIGO AQUI
        pass

    def listar(self) -> List[Projeto]:
        # SEU CÓDIGO AQUI
        pass

    def deletar(self, id: int) -> bool:
        # SEU CÓDIGO AQUI
        pass

    def salvar_tarefa(self, tarefa: Tarefa) -> Tarefa:
        # SEU CÓDIGO AQUI
        pass

    def buscar_tarefa(self, id: int) -> Optional[Tarefa]:
        # SEU CÓDIGO AQUI
        pass

    def listar_tarefas_projeto(self, projeto_id: int) -> List[Tarefa]:
        # SEU CÓDIGO AQUI
        pass

    def _salvar_arquivo(self): ...
    def _carregar(self): ...


# ═══════════════════════════════════════════════════════════════
# 3. EVENT BUS E OBSERVERS
# ═══════════════════════════════════════════════════════════════

class EventBus:
    _instancia = None

    def __new__(cls):
        # SEU CÓDIGO AQUI — Singleton
        pass

    def __init__(self):
        if not hasattr(self, "_listeners"):
            self._listeners: dict[str, List[Callable]] = defaultdict(list)

    def on(self, evento: str, callback: Callable):
        self._listeners[evento].append(callback)

    def emit(self, evento: str, **dados):
        for cb in self._listeners.get(evento, []):
            cb(**dados)


class NotificadorEmail:
    def __init__(self, bus: EventBus):
        bus.on("tarefa_criada",     self.notificar_criacao)
        bus.on("tarefa_concluida",  self.notificar_conclusao)
        bus.on("membro_adicionado", self.notificar_membro)

    def notificar_criacao(self, **dados):
        # SEU CÓDIGO AQUI — simula envio de email
        pass

    def notificar_conclusao(self, **dados):
        # SEU CÓDIGO AQUI
        pass

    def notificar_membro(self, **dados):
        # SEU CÓDIGO AQUI
        pass


# ═══════════════════════════════════════════════════════════════
# 4. SERVICES
# ═══════════════════════════════════════════════════════════════

def _hash_senha(senha: str) -> str:
    return hashlib.sha256(senha.encode()).hexdigest()


class UsuarioService:
    def __init__(self, repo: UsuarioRepository, bus: EventBus):
        self._repo = repo
        self._bus = bus

    def criar(self, nome: str, email: str, senha: str,
              perfil: Perfil = None) -> Usuario:
        # SEU CÓDIGO AQUI
        pass

    def autenticar(self, email: str, senha: str) -> Optional[Usuario]:
        # SEU CÓDIGO AQUI — retorna usuario se senha correta
        pass

    def listar(self) -> List[Usuario]:
        return self._repo.listar()


class ProjetoService:
    def __init__(self, repo: ProjetoRepository,
                 usuario_repo: UsuarioRepository,
                 bus: EventBus):
        self._repo = repo
        self._usuario_repo = usuario_repo
        self._bus = bus

    def criar(self, nome: str, descricao: str, criador_id: int) -> Projeto:
        # SEU CÓDIGO AQUI
        pass

    def adicionar_membro(self, projeto_id: int, usuario_id: int) -> Projeto:
        # SEU CÓDIGO AQUI
        pass

    def criar_tarefa(self, projeto_id: int, titulo: str, descricao: str,
                     prioridade: Prioridade = None,
                     prazo: Optional[date] = None) -> Tarefa:
        # SEU CÓDIGO AQUI
        pass

    def atribuir_tarefa(self, tarefa_id: int, usuario_id: int) -> Tarefa:
        # SEU CÓDIGO AQUI
        pass

    def concluir_tarefa(self, tarefa_id: int) -> Tarefa:
        # SEU CÓDIGO AQUI
        pass

    def relatorio(self, projeto_id: int) -> dict:
        # SEU CÓDIGO AQUI — retorna estatísticas do projeto
        pass


# ═══════════════════════════════════════════════════════════════
# 5. TESTES
# ═══════════════════════════════════════════════════════════════

class TestUsuarioService(unittest.TestCase):
    def setUp(self):
        self.mock_repo = MagicMock()
        self.mock_bus  = MagicMock()
        self.service   = UsuarioService(self.mock_repo, self.mock_bus)

    def test_criar_usuario(self):
        # SEU CÓDIGO AQUI
        pass

    def test_senha_hash_nao_igual_original(self):
        # SEU CÓDIGO AQUI — garante que a senha é hasheada
        pass

    def test_autenticar_sucesso(self):
        # SEU CÓDIGO AQUI
        pass

    def test_autenticar_falha(self):
        # SEU CÓDIGO AQUI
        pass

    def test_email_duplicado(self):
        # SEU CÓDIGO AQUI
        pass


class TestProjetoService(unittest.TestCase):
    def setUp(self):
        self.mock_proj_repo   = MagicMock()
        self.mock_user_repo   = MagicMock()
        self.mock_bus         = MagicMock()
        self.service = ProjetoService(
            self.mock_proj_repo, self.mock_user_repo, self.mock_bus
        )

    def test_criar_projeto(self):
        # SEU CÓDIGO AQUI
        pass

    def test_adicionar_membro(self):
        # SEU CÓDIGO AQUI
        pass

    def test_criar_tarefa(self):
        # SEU CÓDIGO AQUI
        pass

    def test_concluir_tarefa(self):
        # SEU CÓDIGO AQUI
        pass

    def test_tarefa_emite_evento(self):
        # SEU CÓDIGO AQUI — verifica se bus.emit foi chamado
        pass


# ═══════════════════════════════════════════════════════════════
# 6. CLI
# ═══════════════════════════════════════════════════════════════

class CLI:
    def __init__(self):
        self.bus          = EventBus()
        self.user_repo    = UsuarioRepository()
        self.proj_repo    = ProjetoRepository()
        self.user_service = UsuarioService(self.user_repo, self.bus)
        self.proj_service = ProjetoService(self.proj_repo, self.user_repo, self.bus)
        self._notificador = NotificadorEmail(self.bus)
        self._usuario_logado: Optional[Usuario] = None

    def menu_principal(self):
        # SEU CÓDIGO AQUI — loop com opções numeradas
        pass

    def _login(self):
        # SEU CÓDIGO AQUI
        pass

    def _criar_usuario(self):
        # SEU CÓDIGO AQUI
        pass

    def _criar_projeto(self):
        # SEU CÓDIGO AQUI
        pass

    def _criar_tarefa(self):
        # SEU CÓDIGO AQUI
        pass

    def _listar_projetos(self):
        # SEU CÓDIGO AQUI
        pass

    def _relatorio(self):
        # SEU CÓDIGO AQUI
        pass


# ═══════════════════════════════════════════════════════════════
# 7. PONTO DE ENTRADA
# ═══════════════════════════════════════════════════════════════

if __name__ == "__main__":
    import sys

    if "--test" in sys.argv:
        # Modo de testes
        loader = unittest.TestLoader()
        suite = unittest.TestSuite()
        suite.addTests(loader.loadTestsFromTestCase(TestUsuarioService))
        suite.addTests(loader.loadTestsFromTestCase(TestProjetoService))
        runner = unittest.TextTestRunner(verbosity=2)
        runner.run(suite)
    else:
        # Modo interativo
        cli = CLI()
        cli.menu_principal()
