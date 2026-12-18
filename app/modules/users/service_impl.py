
from app.modules.users.service import UserService
from app.modules.users.repository import UserRepository
from app.modules.users.mapper import UserMapper
from app.modules.users.schemas import UserCreate, UserResponse
from app.modules.users.exceptions import (
    UserAlreadyExistsException,
    UserNotFoundException
)
from app.modules.roles.service import RoleService


class UserServiceImpl(UserService):

    def __init__(
        self,
        user_repository: UserRepository,
        role_service: RoleService
    ):
        self.user_repository = user_repository
        self.role_service = role_service

    def create_user(self, user_data: UserCreate) -> UserResponse:

        # 1. Vérifier si l'email existe déjà
        existing_user = self.user_repository.get_by_email(user_data.email)

        if existing_user:
            raise UserAlreadyExistsException(user_data.email)

        # 2. Vérifier si le rôle existe
        self.role_service.get_role_by_id(user_data.id_role)

        # 3. Transformer UserCreate en User
        user = UserMapper.to_model(user_data)

        # 4. Enregistrer l'utilisateur
        created_user = self.user_repository.create(user)

        # 5. Transformer User en UserResponse
        return UserResponse.model_validate(created_user)

    def get_user_by_id(self, user_id: int) -> UserResponse:

        user = self.user_repository.get_by_id(user_id)

        if user is None:
            raise UserNotFoundException(user_id)

        return UserResponse.model_validate(user)

    def get_user_by_email(self, email: str) -> UserResponse:

        user = self.user_repository.get_by_email(email)

        if user is None:
            raise UserNotFoundException(email)

        return UserResponse.model_validate(user)
