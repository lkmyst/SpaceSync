from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import DateTime, Enum, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from spacesync.database.base import Base
from spacesync.models.enums import StatusType, enum_values

if TYPE_CHECKING:
    from spacesync.models.facility import Facility
    from spacesync.models.user import User


class Booking(Base):
    __tablename__ = "booking"

    booking_id: Mapped[int] = mapped_column(
        primary_key=True
    )

    user_id: Mapped[int] = mapped_column(
        ForeignKey("user.user_id"),
        nullable=False
    )

    facility_id: Mapped[int] = mapped_column(
        ForeignKey("facility.facility_id"),
        nullable=False
    )

    start_time: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False
    )

    end_time: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False
    )

    status: Mapped[StatusType] = mapped_column(
        Enum(
            StatusType,
            values_callable=enum_values,
            create_constraint=True
        ),
        nullable=False
    )

    reviewed_by: Mapped[int | None] = mapped_column(
        ForeignKey("user.user_id"),
        nullable=True
    )

    reviewed_at: Mapped[datetime | None] = mapped_column(
        DateTime,
        nullable=True
    )

    user: Mapped[User] = relationship(
        foreign_keys=[user_id],
        back_populates="bookings"
    )

    facility: Mapped[Facility] = relationship(
        back_populates="bookings"
    )

    reviewer: Mapped[User | None] = relationship(
        foreign_keys=[reviewed_by],
        back_populates="reviewed_bookings"
    )
