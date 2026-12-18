
from pydantic import BaseModel, ConfigDict, Field


class RoleCreate(BaseModel):
    nom: str = Field(
        min_length=3,
        max_length=30
    )


class RoleResponse(BaseModel):
    id: int
    nom: str

    model_config = ConfigDict(from_attributes=True)
