from datetime import datetime

from sqlalchemy import Boolean, Column, DateTime, Float, Integer, String, Text

from app.db.base_class import Base


class Perfume(Base):
    __tablename__ = "perfumes"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String, nullable=False, index=True)
    brand = Column(String, nullable=True)
    description = Column(Text, default="")
    price = Column(Float, nullable=False)

    image_url = Column(String, nullable=True)
    public_id = Column(String, nullable=True)

    is_active = Column(Boolean, default=True, nullable=False, index=True)

    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(
        DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow,
        nullable=False,
    )
