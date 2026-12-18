from sqlalchemy import String,ForeignKey,Enum
from sqlalchemy.orm import Mapped,mapped_column,relationship
import enum

from app.core.database import Base

class UserStatus(enum.Enum):
    ACTIF = "ACTIF"
    BLOQUE="BLOQUE"


class User(Base):
    __tablename__ = "users"

    id:Mapped[int]=mapped_column(
        primary_key=True,
        index=True)

    nom:Mapped[str]=mapped_column(
        String(30),
        nullable=False
    )

    prenom:Mapped[str]=mapped_column(
        String(30),
        nullable=False
    )

    email:Mapped[str]=mapped_column(
        String(50),
        unique=True,
        nullable=False,
        index=True
    )

    statut:Mapped[UserStatus] = mapped_column(
        Enum(UserStatus),
        default=UserStatus.ACTIF,
        server_default=UserStatus.ACTIF.value,
        nullable=False
    )

    id_role:Mapped[int]=mapped_column(
        ForeignKey("roles.id"),
        nullable=False
    )

    role=relationship("Role")