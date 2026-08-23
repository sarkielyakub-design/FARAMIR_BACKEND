from app.db.base_class import Base

# IMPORT ALL MODELS HERE

from app.models.user import User
from app.models.package import Package
from app.models.ticket import Ticket
from app.models.bookings import Booking
from app.models.contact import ContactMessage
from app.models.flight_booking import FlightBooking
from app.models.flight_booking_history import FlightBookingHistory
from app.models.perfume import Perfume
from app.models.chat import Chat
from app.models.token_blacklist import TokenBlacklist