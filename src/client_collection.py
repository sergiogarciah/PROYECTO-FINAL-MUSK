"""Colección de clientes."""


class ClientCollection:
    """Lista de clientes con métodos de consulta."""

    def __init__(self, clients):
        # Se guarda una copia para no depender de la lista original
        self.clients = list(clients)

    def get_client_by_id(self, client_id):
        """Devuelve el cliente con ese id, o None si no existe."""
        for client in self.clients:
            if client.client_id == client_id:
                return client
        return None

    def clients_by_country(self, country):
        """Devuelve la lista de clientes de un país."""
        return [client for client in self.clients if client.country == country]
