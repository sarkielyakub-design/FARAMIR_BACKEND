import os

from sqlalchemy.orm import Session

from app.db.session import SessionLocal
from app.models.user import User
from app.core.security import hash_password


def init_admin():
    db: Session = SessionLocal()

    try:
        admin_email = os.getenv("ADMIN_EMAIL")
        admin_password = os.getenv("ADMIN_PASSWORD")
        admin_name = os.getenv("ADMIN_NAME", "Faramir Administrator")

        if not admin_email or not admin_password:
            print("⚠️ ADMIN_EMAIL/ADMIN_PASSWORD not configured; skipping admin bootstrap.")
            return

        admin = db.query(User).filter(User.email == admin_email).first()

        if not admin:
            admin = User(
                name=admin_name,
                email=admin_email,
                password=hash_password(admin_password),
                role="admin",
                is_admin=True,
                is_verified=True,
            )
            db.add(admin)
            print(f"✅ Faramir admin created: {admin_email}")
        else:
            admin.is_verified = True
            admin.is_admin = True
            admin.role = "admin"
            print(f"✅ Faramir admin already exists: {admin_email}")

        db.commit()
    finally:
        db.close()
