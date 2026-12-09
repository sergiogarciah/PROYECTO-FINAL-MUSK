"""Clase Client."""


class Client:
    """Cliente con id, nombre, país y fecha de alta."""

    def __init__(self, client_id, name, country, signup_date):
        self.client_id = client_id
        self.name = name
        self.country = country
        self.signup_date = signup_date

    def to_dict(self):
        """Devuelve el cliente como diccionario, listo para exportar a JSON."""
        return {
            "client_id": self.client_id,
            "name": self.name,
            "country": self.country,
            "signup_date": self.signup_date,
        }
