"""Funciones puras para filtrar y sumar ventas.

Ninguna modifica la lista que recibe: siempre devuelven un resultado nuevo.
"""

from functools import reduce


def filter_sales_by_client(sales, client_id):
    """Devuelve las ventas de un cliente."""
    return list(filter(lambda sale: sale.client_id == client_id, sales))


def filter_sales_by_category(sales, category):
    """Devuelve las ventas de una categoría."""
    return list(filter(lambda sale: sale.category == category, sales))


def filter_sales_by_date(sales, start_date, end_date):
    """Devuelve las ventas entre dos fechas (YYYY-MM-DD), ambas incluidas."""
    # Con este formato, comparar como texto equivale a comparar fechas
    return list(filter(lambda sale: start_date <= sale.date <= end_date, sales))


def sum_amounts(sales):
    """Suma los importes de una lista de ventas (0.0 si está vacía)."""
    amounts = map(lambda sale: sale.amount, sales)
    return reduce(lambda total, amount: total + amount, amounts, 0.0)
