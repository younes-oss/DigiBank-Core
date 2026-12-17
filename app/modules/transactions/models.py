
import enum
from datetime import datetime
from decimal import Decimal

from sqlalchemy import (
    Enum,
    Numeric,
    String,
    DateTime,
    CheckConstraint,
    func,
    ForeignKey
)

from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class TransactionType(enum.Enum):
    DEPOT = "DEPOT"
    RETRAIT = "RETRAIT"
    VIREMENT = "VIREMENT"


class Transaction(Base):

    __tablename__ = "transactions"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        index=True
    )

    type: Mapped[TransactionType] = mapped_column(
        Enum(TransactionType),
        nullable=False
    )

    montant: Mapped[Decimal] = mapped_column(
        Numeric(15, 2),
        nullable=False
    )

    date: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    motif: Mapped[str | None] = mapped_column(
        String(150),
        nullable=True
    )

    __table_args__ = (
        CheckConstraint(
            "montant > 0",
            name="ck_transaction_montant_positive"
        ),
    )

    __mapper_args__ = {
        "polymorphic_on": type
    }


class Deposit(Transaction):
    __tablename__ = "deposits"

    id: Mapped[int] = mapped_column(
        ForeignKey("transactions.id"),
        primary_key=True
    )

    idcompte: Mapped[int] = mapped_column(
        ForeignKey("accounts.id"),
        nullable=False
    )

    __mapper_args__ = {
        "polymorphic_identity": TransactionType.DEPOT
    }


class Withdrawal(Transaction):
    __tablename__ = "withdrawals"

    id: Mapped[int] = mapped_column(
        ForeignKey("transactions.id"),
        primary_key=True
    )

    idcompte: Mapped[int] = mapped_column(
        ForeignKey("accounts.id"),
        nullable=False
    )

    __mapper_args__ = {
        "polymorphic_identity": TransactionType.RETRAIT
    }


class Transfer(Transaction):
    __tablename__ = "transfers"

    id: Mapped[int] = mapped_column(
        ForeignKey("transactions.id"),
        primary_key=True
    )

    idcomptesource: Mapped[int] = mapped_column(
        ForeignKey("accounts.id"),
        nullable=False
    )

    idcompte_destination: Mapped[int] = mapped_column(
        ForeignKey("accounts.id"),
        nullable=False
    )

    __mapper_args__ = {
        "polymorphic_identity": TransactionType.VIREMENT
    }
