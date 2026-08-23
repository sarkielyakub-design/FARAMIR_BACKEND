from sqlalchemy import (
    Column,
    Integer,
    String,
    Float,
    DateTime,
    Boolean,
    Text,
)
from sqlalchemy.sql import func

from app.db.base_class import Base


class FlightBooking(Base):
    __tablename__ = "flight_bookings"

    # ===============================
    # BASIC
    # ===============================

    id = Column(Integer, primary_key=True, index=True)

    booking_reference = Column(
        String,
        unique=True,
        index=True,
    )

    pnr = Column(
        String,
        nullable=True,
    )

    ticket_number = Column(
        String,
        nullable=True,
    )

    airline = Column(String)

    # ===============================
    # FLIGHT
    # ===============================

    origin = Column(String)

    destination = Column(String)

    departure_date = Column(String)

    return_date = Column(
        String,
        nullable=True,
    )

    travel_class = Column(String)

    # ===============================
    # PASSENGER
    # ===============================

    first_name = Column(String)

    middle_name = Column(
        String,
        nullable=True,
    )

    last_name = Column(String)

    gender = Column(String)

    date_of_birth = Column(String)

    nationality = Column(String)

    # ===============================
    # PASSPORT
    # ===============================

    passport_number = Column(String)

    passport_issue_date = Column(String)

    passport_expiry_date = Column(String)

    passport_issuing_country = Column(String)

    # ===============================
    # CONTACT
    # ===============================

    email = Column(String)

    phone = Column(String)

    # ===============================
    # PAYMENT
    # ===============================

    amount = Column(Float)

    payment_reference = Column(
        String,
        nullable=True,
    )

    payment_status = Column(
        String,
        default="pending",
    )
    # pending
    # paid
    # failed
    # refunded (optional)

    # ===============================
    # BOOKING STATUS
    # ===============================

    booking_status = Column(
        String,
        default="pending",
    )

    # pending
    # confirmed
    # ticketed
    # rebooking_requested
    # rebooked
    # cancelled

    # ===============================
    # REBOOKING
    # ===============================

    rebooking_requested = Column(
        Boolean,
        default=False,
    )

    rebooking_reason = Column(
        Text,
        nullable=True,
    )

    new_departure_date = Column(
        String,
        nullable=True,
    )

    new_return_date = Column(
        String,
        nullable=True,
    )

    fare_difference = Column(
        Float,
        default=0,
    )

    rebooking_fee = Column(
        Float,
        default=0,
    )

    rebooking_status = Column(
        String,
        default="none",
    )

    # none
    # pending
    # approved
    # rejected
    # completed

    # ===============================
    # CANCELLATION
    # ===============================

    cancellation_reason = Column(
        Text,
        nullable=True,
    )

    cancelled_by = Column(
        String,
        nullable=True,
    )
    # customer
    # admin

    # ===============================
    # ADMIN
    # ===============================

    admin_note = Column(
        Text,
        nullable=True,
    )

    # ===============================
    # TIMESTAMPS
    # ===============================

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
    )

    updated_at = Column(
        DateTime(timezone=True),
        onupdate=func.now(),
    )