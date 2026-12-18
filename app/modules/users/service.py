
from abc import ABC, abstractmethod

from app.modules.users.schemas import UserCreate, UserResponse


class UserService(ABC):

    @abstractmethod
    def create_user(self, user_data: UserCreate) -> UserResponse:
        pass

    @abstractmethod
    def get_user_by_id(self, user_id: int) -> UserResponse:
        pass

    @abstractmethod
    def get_user_by_email(self, email: str) -> UserResponse:
        pass
