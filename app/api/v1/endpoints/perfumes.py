from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.api.deps import get_db
from app.models.perfume import Perfume
from app.schemas.perfume import PerfumeOut

router = APIRouter()


@router.get("", response_model=dict)
def get_public_perfumes(db: Session = Depends(get_db)):
    perfumes = (
        db.query(Perfume)
        .filter(Perfume.is_active.is_(True))
        .order_by(Perfume.created_at.desc())
        .all()
    )

    data = [
        PerfumeOut.model_validate(perfume)
        for perfume in perfumes
    ]

    return {
        "success": True,
        "count": len(data),
        "data": data,
    }


@router.get("/{perfume_id}", response_model=PerfumeOut)
def get_public_perfume(
    perfume_id: int,
    db: Session = Depends(get_db),
):
    perfume = (
        db.query(Perfume)
        .filter(
            Perfume.id == perfume_id,
            Perfume.is_active.is_(True),
        )
        .first()
    )

    if not perfume:
        raise HTTPException(status_code=404, detail="Perfume not found")

    return perfume
