from fastapi import APIRouter, Depends, status

from app.modules.roles.schemas import RoleCreate, RoleResponse
from app.modules.roles.service import RoleService
from app.modules.roles.dependencies import get_role_service


router = APIRouter(
    prefix="/roles",
    tags=["Roles"]
)


@router.post(
    "/",
    response_model=RoleResponse,
    status_code=status.HTTP_201_CREATED
)
def create_role(
    role_data: RoleCreate,
    role_service: RoleService = Depends(get_role_service)
) -> RoleResponse:

    return role_service.create_role(role_data)


@router.get(
    "/",
    response_model=list[RoleResponse]
)
def get_all_roles(
    role_service: RoleService = Depends(get_role_service)
) -> list[RoleResponse]:

    return role_service.get_all_roles()


@router.get(
    "/{role_id}",
    response_model=RoleResponse
)
def get_role_by_id(
    role_id: int,
    role_service: RoleService = Depends(get_role_service)
) -> RoleResponse:

    return role_service.get_role_by_id(role_id)