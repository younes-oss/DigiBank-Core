from fastapi import Depends
from sqlalchemy.orm import Session

from app.core.database import get_db

from app.modules.roles.repository import RoleRepository
from app.modules.roles.service import RoleService
from app.modules.roles.service_impl import RoleServiceImpl


def get_role_service(
    db: Session = Depends(get_db)
) -> RoleService:

    role_repository = RoleRepository(db)

    role_service = RoleServiceImpl(role_repository)

    return role_service