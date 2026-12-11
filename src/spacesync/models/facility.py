from typing import TYPE_CHECKING

from sqlalchemy import Boolean, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from spacesync.database.base import Base

if TYPE_CHECKING:
    from spacesync.models.booking import Booking


class Facility(Base):
    __tablename__ = "facility"

    facility_id: Mapped[int] = mapped_column(
        primary_key=True
    )

    facility_name: Mapped[str] = mapped_column(
        String(50),
        nullable=False
    )

    need_review: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False
    )

    bookings: Mapped[list[Booking]] = relationship(
        back_populates="facility"
    )
