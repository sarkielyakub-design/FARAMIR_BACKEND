from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from uuid import uuid4

from app.db.session import get_db
from app.models.flight_booking import FlightBooking
from app.schemas.flight_booking import FlightBookingCreate

router = APIRouter(tags=["Flight Bookings"])


# ======================================
# CREATE BOOKING
# ======================================

@router.post("/")
async def create_booking(
    payload: FlightBookingCreate,
    db: Session = Depends(get_db),
):

    reference = f"FLT-{str(uuid4())[:8]}"

    booking = FlightBooking(
        booking_reference=reference,
        airline=payload.airline,

        origin=payload.origin,
        destination=payload.destination,

        departure_date=payload.departure_date,
        return_date=payload.return_date,

        first_name=payload.first_name,
        middle_name=payload.middle_name,
        last_name=payload.last_name,

        gender=payload.gender,
        date_of_birth=payload.date_of_birth,

        nationality=payload.nationality,

        passport_number=payload.passport_number,
        passport_issue_date=payload.passport_issue_date,
        passport_expiry_date=payload.passport_expiry_date,
        passport_issuing_country=payload.passport_issuing_country,

        email=payload.email,
        phone=payload.phone,

        travel_class=payload.travel_class,

        amount=payload.amount,

        payment_status="pending",
        booking_status="pending",

        rebooking_requested=False,
        rebooking_status="none",
    )

    db.add(booking)
    db.commit()
    db.refresh(booking)

    return {
        "message": "Booking created successfully",
        "booking_id": booking.id,
        "booking_reference": booking.booking_reference,
    }


# ======================================
# GET ALL BOOKINGS
# ======================================

@router.get("/")
async def get_bookings(
    db: Session = Depends(get_db),
):
    return db.query(FlightBooking).all()


# ======================================
# GET SINGLE BOOKING
# ======================================

@router.get("/{booking_id}")
async def get_booking(
    booking_id: int,
    db: Session = Depends(get_db),
):

    booking = (
        db.query(FlightBooking)
        .filter(FlightBooking.id == booking_id)
        .first()
    )

    if not booking:
        raise HTTPException(
            status_code=404,
            detail="Booking not found",
        )

    return booking


# ======================================
# CONFIRM BOOKING
# ======================================

@router.put("/{booking_id}/confirm")
async def confirm_booking(
    booking_id: int,
    db: Session = Depends(get_db),
):

    booking = db.query(FlightBooking).filter(
        FlightBooking.id == booking_id
    ).first()

    if not booking:
        raise HTTPException(404, "Booking not found")

    booking.booking_status = "confirmed"

    db.commit()

    return {
        "message": "Booking confirmed"
    }


# ======================================
# ISSUE TICKET
# ======================================

@router.put("/{booking_id}/ticket")
async def issue_ticket(
    booking_id: int,
    db: Session = Depends(get_db),
):

    booking = db.query(FlightBooking).filter(
        FlightBooking.id == booking_id
    ).first()

    if not booking:
        raise HTTPException(404, "Booking not found")

    booking.booking_status = "ticketed"

    booking.ticket_number = f"176-{uuid4().hex[:10]}"

    booking.pnr = uuid4().hex[:6].upper()

    db.commit()

    return {
        "message": "Ticket issued successfully",
        "ticket_number": booking.ticket_number,
        "pnr": booking.pnr,
    }


# ======================================
# REQUEST REBOOKING
# ======================================

@router.put("/{booking_id}/request-rebooking")
async def request_rebooking(
    booking_id: int,
    payload: dict,
    db: Session = Depends(get_db),
):

    booking = db.query(FlightBooking).filter(
        FlightBooking.id == booking_id
    ).first()

    if not booking:
        raise HTTPException(404, "Booking not found")

    booking.rebooking_requested = True
    booking.booking_status = "rebooking_requested"

    booking.new_departure_date = payload.get(
        "new_departure_date"
    )

    booking.new_return_date = payload.get(
        "new_return_date"
    )

    booking.rebooking_reason = payload.get(
        "reason"
    )

    booking.rebooking_status = "pending"

    db.commit()

    return {
        "message": "Rebooking request submitted"
    }


# ======================================
# APPROVE REBOOKING
# ======================================

@router.put("/{booking_id}/approve-rebooking")
async def approve_rebooking(
    booking_id: int,
    db: Session = Depends(get_db),
):

    booking = db.query(FlightBooking).filter(
        FlightBooking.id == booking_id
    ).first()

    if not booking:
        raise HTTPException(404, "Booking not found")

    booking.rebooking_status = "approved"
    booking.booking_status = "rebooked"

    db.commit()

    return {
        "message": "Rebooking approved"
    }


# ======================================
# REJECT REBOOKING
# ======================================

@router.put("/{booking_id}/reject-rebooking")
async def reject_rebooking(
    booking_id: int,
    db: Session = Depends(get_db),
):

    booking = db.query(FlightBooking).filter(
        FlightBooking.id == booking_id
    ).first()

    if not booking:
        raise HTTPException(404, "Booking not found")

    booking.rebooking_status = "rejected"

    db.commit()

    return {
        "message": "Rebooking rejected"
    }


# ======================================
# CANCEL BOOKING
# ======================================

@router.put("/{booking_id}/cancel")
async def cancel_booking(
    booking_id: int,
    db: Session = Depends(get_db),
):

    booking = db.query(FlightBooking).filter(
        FlightBooking.id == booking_id
    ).first()

    if not booking:
        raise HTTPException(404, "Booking not found")

    booking.booking_status = "cancelled"

    db.commit()

    return {
        "message": "Booking cancelled"
    }


# ======================================
# ADMIN NOTE
# ======================================

@router.put("/{booking_id}/admin-note")
async def add_admin_note(
    booking_id: int,
    payload: dict,
    db: Session = Depends(get_db),
):

    booking = db.query(FlightBooking).filter(
        FlightBooking.id == booking_id
    ).first()

    if not booking:
        raise HTTPException(404, "Booking not found")

    booking.admin_note = payload.get("note")

    db.commit()

    return {
        "message": "Admin note saved"
    }