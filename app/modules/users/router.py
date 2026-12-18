
from fastapi import APIRouter, Depends, status

from app.modules.users.schemas import UserCreate, UserResponse
from app.modules.users.service import UserService
from app.modules.users.dependencies import get_user_service


router = APIRouter(
    prefix="/users",
    tags=["Users"]
)


@router.post(
    "/",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED
)
def create_user(
    user_data: UserCreate,
    user_service: UserService = Depends(get_user_service)
) -> UserResponse:

    return user_service.create_user(user_data)


@router.get(
    "/by-email/{email}",
    response_model=UserResponse
)
def get_user_by_email(
    email: str,
    user_service: UserService = Depends(get_user_service)
) -> UserResponse:

    return user_service.get_user_by_email(email)


@router.get(
    "/{user_id}",
    response_model=UserResponse
)
def get_user_by_id(
    user_id: int,
    user_service: UserService = Depends(get_user_service)
) -> UserResponse:

    return user_service.get_user_by_id(user_id)
