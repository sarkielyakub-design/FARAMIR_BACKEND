from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field


class PerfumeCreate(BaseModel):
    name: str = Field(..., min_length=2, max_length=255)
    brand: Optional[str] = None
    description: str = ""
    price: float = Field(..., gt=0)
    is_active: bool = True


class PerfumeUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=2, max_length=255)
    brand: Optional[str] = None
    description: Optional[str] = None
    price: Optional[float] = Field(None, gt=0)
    is_active: Optional[bool] = None


class PerfumeOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    brand: Optional[str]
    description: str
    price: float
    image_url: Optional[str]
    is_active: bool
    created_at: datetime
    updated_at: datetime
