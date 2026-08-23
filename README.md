# Faramir Travel Agency Backend

FastAPI backend for Faramir Travel Agency.

## Core modules carried over from the previous travel backend
- Authentication and customer accounts
- Travel packages
- Ticket management
- Package/ticket bookings
- Flight search and flight bookings
- Flight payment flow
- Paystack payment integration
- Contact messages
- Admin management
- Cloudinary media uploads
- Email notifications

## Faramir-specific addition
- Perfume catalog
  - Admin create/read/update/delete
  - Image upload through Cloudinary
  - Activate/deactivate products
  - Public endpoints expose active perfumes only

## Security
The source archive intentionally does not include `.env` or the original virtual environment.
Create a local `.env` from `.env.example` and never commit real secrets.

## Run
```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Swagger: `/docs`
Health: `/health`
# FARAMIR_BACKEND
