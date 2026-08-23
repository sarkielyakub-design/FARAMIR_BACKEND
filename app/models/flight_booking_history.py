from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from sqlalchemy.sql import func

from app.db.base_class import Base


class FlightBookingHistory(Base):
    __tablename__ = "flight_booking_history"

    id = Column(Integer, primary_key=True, index=True)

    booking_id = Column(
        Integer,
        ForeignKey("flight_bookings.id", ondelete="CASCADE")
    )

    action = Column(String)

    description = Column(String)

    performed_by = Column(
        String,
        default="System"
    )

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )