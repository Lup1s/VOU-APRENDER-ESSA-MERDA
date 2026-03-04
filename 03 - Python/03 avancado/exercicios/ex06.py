# ============================================================
# EXERCÍCIO 06 — Testes Unitários com unittest
# Nível: Avançado
# Tema: unittest.TestCase, setUp, assertRaises, mock
# ============================================================
#
# Escreva uma suíte completa de testes para as classes e
# funções fornecidas abaixo.
#
# REQUISITOS:
# Escreva testes para:
# 1. Classe Pilha:
#    - TestPilha: push, pop, peek, is_empty, tamanho, pop_em_vazia
#    - Usar setUp para criar instância fresca a cada teste
#
# 2. Funções matemáticas:
#    - TestMatematica: dividir (normal, por zero, float),
#      raiz_quadrada (positiva, negativa, zero)
#
# 3. Classe Carrinho:
#    - TestCarrinho: adicionar item, remover item, total,
#      desconto, carrinho vazio, item_inexistente
#    - Usar setUp para criar carrinho com itens pré-carregados
#
# 4. Função buscar_usuario (simula I/O):
#    - Usar unittest.mock.patch para mockar a leitura de arquivo
#
# ── Cobertura mínima exigida ─────────────────────────────
# Cada classe de teste deve ter pelo menos 4 métodos de teste.
# O arquivo deve rodar com: python ex06.py
# E também com: python -m pytest ex06.py (se tiver pytest)
#
# 💡 Dicas:
#   - self.assertEqual(resultado, esperado)
#   - self.assertAlmostEqual(float1, float2, places=2)
#   - self.assertRaises(TipoErro, funcao, args)
#   - with self.assertRaises(ValueError): codigo_que_falha()
#   - from unittest.mock import patch, MagicMock
# ============================================================

import unittest
import math
from unittest.mock import patch, MagicMock


# ─── Código a ser testado ────────────────────────────────────

class Pilha:
    def __init__(self):
        self._itens = []

    def push(self, item):
        self._itens.append(item)

    def pop(self):
        if self.is_empty():
            raise IndexError("Pilha vazia.")
        return self._itens.pop()

    def peek(self):
        if self.is_empty():
            raise IndexError("Pilha vazia.")
        return self._itens[-1]

    def is_empty(self) -> bool:
        return len(self._itens) == 0

    @property
    def tamanho(self) -> int:
        return len(self._itens)


def dividir(a: float, b: float) -> float:
    if b == 0:
        raise ZeroDivisionError("Divisão por zero não é permitida.")
    return a / b


def raiz_quadrada(n: float) -> float:
    if n < 0:
        raise ValueError(f"Não é possível calcular raiz de número negativo: {n}")
    return math.sqrt(n)


class Carrinho:
    def __init__(self):
        self._itens: dict[str, dict] = {}

    def adicionar(self, nome: str, preco: float, quantidade: int = 1):
        if preco <= 0:
            raise ValueError("Preço deve ser positivo.")
        if quantidade <= 0:
            raise ValueError("Quantidade deve ser positiva.")
        if nome in self._itens:
            self._itens[nome]["quantidade"] += quantidade
        else:
            self._itens[nome] = {"preco": preco, "quantidade": quantidade}

    def remover(self, nome: str):
        if nome not in self._itens:
            raise KeyError(f"Item '{nome}' não está no carrinho.")
        del self._itens[nome]

    def total(self, desconto_percentual: float = 0) -> float:
        subtotal = sum(
            item["preco"] * item["quantidade"]
            for item in self._itens.values()
        )
        return subtotal * (1 - desconto_percentual / 100)

    def is_vazio(self) -> bool:
        return len(self._itens) == 0


def buscar_usuario_arquivo(caminho: str, user_id: int) -> dict | None:
    """Lê um arquivo JSON e busca usuário pelo id."""
    import json
    with open(caminho, "r") as f:
        usuarios = json.load(f)
    return next((u for u in usuarios if u["id"] == user_id), None)


# ─── Testes ──────────────────────────────────────────────────

class TestPilha(unittest.TestCase):
    def setUp(self):
        """Cria uma pilha fresca antes de cada teste."""
        # SEU CÓDIGO AQUI
        pass

    def test_push_aumenta_tamanho(self):
        # SEU CÓDIGO AQUI
        pass

    def test_pop_retorna_ultimo(self):
        # SEU CÓDIGO AQUI
        pass

    def test_peek_nao_remove(self):
        # SEU CÓDIGO AQUI
        pass

    def test_is_empty_vazia(self):
        # SEU CÓDIGO AQUI
        pass

    def test_is_empty_com_itens(self):
        # SEU CÓDIGO AQUI
        pass

    def test_pop_vazia_levanta_IndexError(self):
        # SEU CÓDIGO AQUI
        pass

    def test_peek_vazia_levanta_IndexError(self):
        # SEU CÓDIGO AQUI
        pass


class TestMatematica(unittest.TestCase):

    def test_dividir_inteiros(self):
        # SEU CÓDIGO AQUI
        pass

    def test_dividir_float(self):
        # SEU CÓDIGO AQUI — use assertAlmostEqual
        pass

    def test_dividir_por_zero(self):
        # SEU CÓDIGO AQUI
        pass

    def test_raiz_positiva(self):
        # SEU CÓDIGO AQUI
        pass

    def test_raiz_zero(self):
        # SEU CÓDIGO AQUI
        pass

    def test_raiz_negativa_levanta_ValueError(self):
        # SEU CÓDIGO AQUI
        pass


class TestCarrinho(unittest.TestCase):
    def setUp(self):
        """Cria um carrinho com alguns itens para cada teste."""
        # SEU CÓDIGO AQUI
        pass

    def test_total_sem_desconto(self):
        # SEU CÓDIGO AQUI
        pass

    def test_total_com_desconto(self):
        # SEU CÓDIGO AQUI
        pass

    def test_adicionar_item_existente(self):
        # SEU CÓDIGO AQUI — adicionar de novo aumenta a quantidade
        pass

    def test_remover_item(self):
        # SEU CÓDIGO AQUI
        pass

    def test_remover_inexistente_levanta_KeyError(self):
        # SEU CÓDIGO AQUI
        pass

    def test_adicionar_preco_negativo(self):
        # SEU CÓDIGO AQUI
        pass

    def test_carrinho_vazio(self):
        carrinho_vazio = Carrinho()
        self.assertTrue(carrinho_vazio.is_vazio())
        self.assertEqual(carrinho_vazio.total(), 0.0)


class TestBuscarUsuario(unittest.TestCase):

    def test_usuario_encontrado(self):
        """Mock do open() para simular arquivo JSON."""
        dados_mock = '[{"id": 1, "nome": "Ana"}, {"id": 2, "nome": "Bob"}]'
        with patch("builtins.open", unittest.mock.mock_open(read_data=dados_mock)):
            resultado = buscar_usuario_arquivo("fake.json", 1)
            self.assertEqual(resultado["nome"], "Ana")

    def test_usuario_nao_encontrado(self):
        """Usuário com id inexistente deve retornar None."""
        dados_mock = '[{"id": 1, "nome": "Ana"}]'
        with patch("builtins.open", unittest.mock.mock_open(read_data=dados_mock)):
            resultado = buscar_usuario_arquivo("fake.json", 99)
            self.assertIsNone(resultado)

    def test_arquivo_nao_encontrado(self):
        """FileNotFoundError deve propagar."""
        with patch("builtins.open", side_effect=FileNotFoundError):
            with self.assertRaises(FileNotFoundError):
                buscar_usuario_arquivo("nao_existe.json", 1)


# ─── Executar ─────────────────────────────────────────────────
if __name__ == "__main__":
    unittest.main(verbosity=2)
