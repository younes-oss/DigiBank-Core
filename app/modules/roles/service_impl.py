from app.modules.roles.service import RoleService
from app.modules.roles.repository import RoleRepository
from app.modules.roles.mapper import RoleMapper

from app.modules.roles.schemas import RoleCreate, RoleResponse

from app.modules.roles.exceptions import (
    RoleNotFoundException,
    RoleAlreadyExistsException
)


class RoleServiceImpl(RoleService):

    def __init__(self, role_repository: RoleRepository):
        self.role_repository = role_repository

    def create_role(self, role_data: RoleCreate) -> RoleResponse:

        # 1. Vérifier si le rôle existe déjà
        existing_role = self.role_repository.get_by_nom(role_data.nom)

        if existing_role:
            raise RoleAlreadyExistsException(role_data.nom)

        # 2. Transformer RoleCreate en Role
        role = RoleMapper.to_model(role_data)

        # 3. Enregistrer le rôle
        created_role = self.role_repository.create(role)

        # 4. Transformer Role en RoleResponse
        return RoleMapper.to_response(created_role)

    def get_role_by_id(self, role_id: int) -> RoleResponse:

        role = self.role_repository.get_by_id(role_id)

        if role is None:
            raise RoleNotFoundException(role_id)

        return RoleMapper.to_response(role)

    def get_all_roles(self) -> list[RoleResponse]:

        roles = self.role_repository.get_all()

        return [
            RoleMapper.to_response(role)
            for role in roles
        ]