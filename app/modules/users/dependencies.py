
from fastapi import Depends
from sqlalchemy.orm import Session

from app.core.database import get_db

from app.modules.users.repository import UserRepository
from app.modules.users.service import UserService
from app.modules.users.service_impl import UserServiceImpl

from app.modules.roles.repository import RoleRepository
from app.modules.roles.service import RoleService
from app.modules.roles.service_impl import RoleServiceImpl


def get_user_service(
    db: Session = Depends(get_db)
) -> UserService:

    # 1. Créer le repository User
    user_repository = UserRepository(db)

    # 2. Créer le repository Role
    role_repository = RoleRepository(db)

    # 3. Créer le service Role
    role_service: RoleService = RoleServiceImpl(role_repository)

    # 4. Créer le service User
    user_service: UserService = UserServiceImpl(
        user_repository=user_repository,
        role_service=role_service
    )

    return user_service
