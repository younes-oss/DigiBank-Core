
class UserAlreadyExistsException(Exception):
    def __init__(self, email: str):
        super().__init__(
            f"Un utilisateur avec l'email {email} existe déjà."
        )


class UserNotFoundException(Exception):
    def __init__(self, identifier: int | str):
        super().__init__(
            f"Utilisateur avec l'identifiant {identifier} introuvable."
        )
