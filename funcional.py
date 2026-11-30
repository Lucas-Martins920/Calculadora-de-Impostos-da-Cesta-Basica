"""
Semana 3 — Programação funcional

Regras: sem classes (exceto a namedtuple Item), sem for/while,
e sem alterar as listas recebidas como parâmetro.
"""

from collections import namedtuple
from functools import reduce

ALIQUOTA_PADRAO = 0.25
ALIQUOTAS = {"cesta_basica": 0.0, "reduzido": 0.10, "padrao": 0.25}

Item = namedtuple("Item", ["nome", "preco", "categoria", "quantidade"], defaults=(1,))


def aliquota(categoria: str) -> float:
    """Retorna a alíquota da categoria. ValueError se a categoria não existir."""
    if categoria not in ALIQUOTAS:
        raise ValueError(f"Categoria desconhecida: {categoria}")
    return ALIQUOTAS[categoria]


def imposto_item(item: Item) -> float:
    """Imposto de um item: round(round(preco * aliquota, 2) * quantidade, 2)."""
    return round(round(item.preco * aliquota(item.categoria), 2) * item.quantidade, 2)


def total_impostos(itens) -> float:
    """Soma dos impostos de todos os itens."""
    return round(sum(map(imposto_item, itens), 0.0), 2)


def total_compra(itens) -> float:
    """Soma de preco * quantidade mais os impostos."""
    subtotal = sum((item.preco * item.quantidade for item in itens), 0.0)
    return round(subtotal + total_impostos(itens), 2)


def filtrar_por_categoria(itens, categoria: str) -> list:
    """Lista nova apenas com os itens da categoria."""
    return list(filter(lambda item: item.categoria == categoria, itens))


def ordenar_por_preco(itens, decrescente: bool = False) -> list:
    """Lista nova ordenada pelo preço unitário."""
    return sorted(itens, key=lambda item: item.preco, reverse=decrescente)


def economia_total(itens) -> float:
    """Quanto o consumidor pagaria a mais se todos tivessem a alíquota padrão."""
    imposto_padrao = sum(
        (round(item.preco * ALIQUOTA_PADRAO, 2) * item.quantidade for item in itens),
        0.0,
    )
    # + 0.0 evita exibir -0.0 quando a diferença é zero
    return round(imposto_padrao - total_impostos(itens), 2) + 0.0


def criar_calculadora(aliquota_padrao: float):
    """
    Retorna calcular(item), que calcula o imposto do item usando outra
    alíquota padrão (cesta básica = 0; reduzido = 40% da padrão; padrão = a própria).
    """
    if aliquota_padrao < 0:
        raise ValueError("A alíquota padrão não pode ser negativa.")

    taxas = {
        "cesta_basica": 0.0,
        "reduzido": 0.4 * aliquota_padrao,
        "padrao": aliquota_padrao,
    }

    def calcular(item: Item) -> float:
        if item.categoria not in taxas:
            raise ValueError(f"Categoria desconhecida: {item.categoria}")
        return round(round(item.preco * taxas[item.categoria], 2) * item.quantidade, 2)

    return calcular


def compor(*funcoes):
    """Retorna função que aplica as funções da direita para a esquerda."""
    def composta(x):
        return reduce(lambda valor, f: f(valor), reversed(funcoes), x)

    return composta


def gerar_relatorio(itens) -> dict:
    """Resumo da compra: valor final por categoria, impostos, total e economia."""
    return {
        "por_categoria": {
            categoria: total_compra(filtrar_por_categoria(itens, categoria))
            for categoria in ALIQUOTAS
        },
        "total_impostos": total_impostos(itens),
        "total": total_compra(itens),
        "economia": economia_total(itens),
    }
