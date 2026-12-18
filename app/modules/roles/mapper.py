from app.modules.roles.models import Role
from app.modules.roles.schemas import RoleCreate, RoleResponse


class RoleMapper:

    @staticmethod
    def to_model(role_data: RoleCreate) -> Role:
        return Role(
            nom=role_data.nom
        )

    @staticmethod
    def to_response(role: Role) -> RoleResponse:
        return RoleResponse.model_validate(role)