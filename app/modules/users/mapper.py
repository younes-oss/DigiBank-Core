
from app.modules.users.models import User
from app.modules.users.schemas import UserCreate


class UserMapper:

    @staticmethod
    def to_model(user_data: UserCreate) -> User:
        return User(
            nom=user_data.nom,
            prenom=user_data.prenom,
            email=user_data.email,
            id_role=user_data.id_role
        )
