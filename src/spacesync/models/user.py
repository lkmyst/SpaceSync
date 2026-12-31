from typing import TYPE_CHECKING

from sqlalchemy import Boolean, CheckConstraint, Enum, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from spacesync.database.base import Base
from spacesync.models.enums import UserType, enum_values

if TYPE_CHECKING:
    from spacesync.models.booking import Booking


class User(Base):
    __tablename__ = "user"

    __table_args__ = (
        CheckConstraint(
            """
            (user_type = 'System' AND password_hash IS NULL)
            OR
            (user_type != 'System' AND password_hash IS NOT NULL)
            """,
            name="ck_user_password_hash_by_user_type",
        ),
    )

    user_id: Mapped[int] = mapped_column(
        primary_key=True
    )

    login_id: Mapped[str] = mapped_column(
        String(50),
        unique=True,
        nullable=False
    )

    password_hash: Mapped[str | None] = mapped_column(
        String(255),
        nullable=True
    )

    display_name: Mapped[str] = mapped_column(
        String(50),
        nullable=False
    )

    user_type: Mapped[UserType] = mapped_column(
        Enum(
            UserType,
            values_callable=enum_values,
            create_constraint=True
        ),
        nullable=False
    )

    is_admin: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False
    )

    bookings: Mapped[list[Booking]] = relationship(
        foreign_keys="Booking.user_id",
        back_populates="user"
    )

    reviewed_bookings: Mapped[list[Booking]] = relationship(
        foreign_keys="Booking.reviewed_by",
        back_populates="reviewer"
    )
