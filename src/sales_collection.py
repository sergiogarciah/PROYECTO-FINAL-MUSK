"""Colección de ventas."""

from src.functional_utils import (
    filter_sales_by_category,
    filter_sales_by_client,
    sum_amounts,
)


class SalesCollection:
    """Lista de ventas con métodos de consulta."""

    def __init__(self, sales):
        # Se guarda una copia para no depender de la lista original
        self.sales = list(sales)

    def sales_by_client(self, client_id):
        """Devuelve todas las ventas de un cliente."""
        return filter_sales_by_client(self.sales, client_id)

    def total_amount_by_client(self, client_id):
        """Devuelve la suma de los importes de un cliente."""
        return sum_amounts(self.sales_by_client(client_id))

    def total_amount_by_category(self, category):
        """Devuelve la suma de los importes de una categoría."""
        return sum_amounts(filter_sales_by_category(self.sales, category))

    def average_sale_by_client(self, client_id):
        """Devuelve el gasto medio por venta de un cliente (0.0 si no tiene ventas)."""
        client_sales = self.sales_by_client(client_id)
        if not client_sales:
            return 0.0
        return sum_amounts(client_sales) / len(client_sales)
