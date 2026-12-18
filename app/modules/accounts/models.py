import enum
from datetime import datetime
from decimal import Decimal


from sqlalchemy import (String,ForeignKey,Enum,Numeric,DateTime,func,UniqueConstraint)

from sqlalchemy.orm import Mapped,mapped_column

from app.core.database import Base

class AccountType(enum.Enum):
    COURANT = "COURANT"
    EPARGNE = "EPARGNE"


class AccountStatus(enum.Enum):
    ACTIF = "ACTIF"
    BLOQUE = "BLOQUE"


class Account(Base):
    __tablename__="accounts"

    __table_args__ =(
        UniqueConstraint(
            "iduser",
            "typecompte",
            name="uq_account_user_type"
        ),
    )

    id:Mapped[int] = mapped_column(
        primary_key=True,
        index=True
    )

    numerocompte:Mapped[str] = mapped_column(
        String(30),
        unique=True,
        nullable=False,
        index=True
    )

    solde:Mapped[Decimal]=mapped_column(
        Numeric(15,2),
        default=Decimal("0.00"),
        server_default="0.00",
        nullable=False
    )

    typecompte: Mapped[AccountType] = mapped_column(
    Enum(AccountType),
    nullable=False
    )
    statut:Mapped[AccountStatus]=mapped_column(
        Enum(AccountStatus),
        default=AccountStatus.ACTIF,
        server_default=AccountStatus.ACTIF.value,
        nullable=False
    )

    dateouverture : Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    iduser:Mapped[int]=mapped_column(
        ForeignKey("users.id"),
        nullable = False,
        index = True
        )