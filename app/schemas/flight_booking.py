from pydantic import BaseModel, EmailStr
from typing import Optional


# ==========================================
# CREATE BOOKING
# ==========================================

class FlightBookingCreate(BaseModel):
    # Flight
    airline: str

    origin: str
    destination: str

    departure_date: str
    return_date: Optional[str] = None

    travel_class: str

    amount: float

    # Passenger
    first_name: str
    middle_name: Optional[str] = None
    last_name: str

    gender: str
    date_of_birth: str

    nationality: str

    # Passport
    passport_number: str
    passport_issue_date: str
    passport_expiry_date: str
    passport_issuing_country: str

    # Contact
    email: EmailStr
    phone: str

    emergency_contact: Optional[str] = None

    # Extra
    special_request: Optional[str] = None


# ==========================================
# REBOOK FLIGHT
# ==========================================

class FlightRebookingRequest(BaseModel):
    new_departure_date: str

    new_return_date: Optional[str] = None

    reason: str


# ==========================================
# ADMIN APPROVE REBOOKING
# ==========================================

class ApproveRebookingRequest(BaseModel):
    fare_difference: float = 0

    rebooking_fee: float = 0

    admin_note: Optional[str] = None


# ==========================================
# ADMIN NOTE
# ==========================================

class AdminNoteRequest(BaseModel):
    note: str


# ==========================================
# CANCEL BOOKING
# ==========================================

class CancelBookingRequest(BaseModel):
    reason: str