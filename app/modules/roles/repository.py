from sqlalchemy import select
from sqlalchemy.orm import Session

from app.modules.roles.models import Role


class RoleRepository:

    def __init__(self, db: Session):
        self.db = db

    def create(self, role: Role) -> Role:
        self.db.add(role)
        self.db.commit()
        self.db.refresh(role)

        return role

    def get_by_id(self, role_id: int) -> Role | None:
        statement = select(Role).where(Role.id == role_id)

        result = self.db.execute(statement)

        return result.scalar_one_or_none()

    def get_by_nom(self, nom: str) -> Role | None:
        statement = select(Role).where(Role.nom == nom)

        result = self.db.execute(statement)

        return result.scalar_one_or_none()

    def get_all(self) -> list[Role]:
        statement = select(Role).order_by(Role.id)

        result = self.db.execute(statement)

        return list(result.scalars().all())