"""
Semana 3 — Programação funcional

Regras: sem classes (exceto a namedtuple Item), sem for/while,
e sem alterar as listas recebidas como parâmetro.
"""

from collections import namedtuple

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
    return round(sum(map(imposto_item, itens)), 2)


def total_compra(itens) -> float:
    """Soma de preco * quantidade mais os impostos."""
    subtotal = sum(item.preco * item.quantidade for item in itens)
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
        round(item.preco * ALIQUOTA_PADRAO, 2) * item.quantidade for item in itens
    )
    return round(imposto_padrao - total_impostos(itens), 2)
