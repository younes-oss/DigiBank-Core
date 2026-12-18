class RoleNotFoundException(Exception):

    def __init__(self, role_id: int):
        self.role_id = role_id

        super().__init__(
            f"Le rôle avec l'identifiant {role_id} est introuvable."
        )


class RoleAlreadyExistsException(Exception):

    def __init__(self, nom: str):
        self.nom = nom

        super().__init__(
            f"Le rôle '{nom}' existe déjà."
        )