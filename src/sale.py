"""Clase Sale."""


class Sale:
    """Venta con id, cliente, producto, categoría, importe y fecha."""

    def __init__(self, sale_id, client_id, product, category, amount, date):
        self.sale_id = sale_id
        self.client_id = client_id
        self.product = product
        self.category = category
        # El CSV entrega el importe como texto, así que se convierte a número
        self.amount = float(amount)
        self.date = date

    def to_dict(self):
        """Devuelve la venta como diccionario, listo para exportar a JSON."""
        return {
            "sale_id": self.sale_id,
            "client_id": self.client_id,
            "product": self.product,
            "category": self.category,
            "amount": self.amount,
            "date": self.date,
        }
