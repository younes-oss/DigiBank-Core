
from pydantic import BaseModel, ConfigDict, EmailStr, Field
from app.modules.users.models import UserStatus


class UserCreate(BaseModel):
    nom: str = Field(min_length=2, max_length=30)
    prenom: str = Field(min_length=2, max_length=30)
    email: EmailStr
    id_role: int = Field(gt=0)


class UserResponse(BaseModel):
    id: int
    nom: str
    prenom: str
    email: EmailStr
    statut: UserStatus
    id_role: int

    model_config = ConfigDict(from_attributes=True)
