from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel

from dependencies import get_db
from models import Fertilizers, Crops

router = APIRouter(prefix="/fertilizers", tags=["Fertilizers"])


class FertilizerCreate(BaseModel):
    crop_id: int
    fertilizer_name: str
    quantity: float
    price: float


@router.post("/")
def create_fertilizer(
    data: FertilizerCreate,
    db: Session = Depends(get_db)
):
    crop = db.query(Crops).filter(Crops.id == data.crop_id).first()

    if crop is None:
        raise HTTPException(status_code=404, detail="Crop not found")

    fertilizer = Fertilizers(**data.model_dump())
    db.add(fertilizer)
    db.commit()
    db.refresh(fertilizer)

    return fertilizer


@router.get("/")
def get_fertilizers(db: Session = Depends(get_db)):
    return db.query(Fertilizers).all()


@router.get("/{fertilizer_id}")
def get_fertilizer(
    fertilizer_id: int,
    db: Session = Depends(get_db)
):
    fertilizer = db.query(Fertilizers).filter(
        Fertilizers.id == fertilizer_id
    ).first()

    if fertilizer is None:
        raise HTTPException(status_code=404, detail="Fertilizer not found")

    return fertilizer


@router.put("/{fertilizer_id}")
def update_fertilizer(
    fertilizer_id: int,
    data: FertilizerCreate,
    db: Session = Depends(get_db)
):
    fertilizer = db.query(Fertilizers).filter(
        Fertilizers.id == fertilizer_id
    ).first()

    if fertilizer is None:
        raise HTTPException(status_code=404, detail="Fertilizer not found")

    crop = db.query(Crops).filter(Crops.id == data.crop_id).first()

    if crop is None:
        raise HTTPException(status_code=404, detail="Crop not found")

    for key, value in data.model_dump().items():
        setattr(fertilizer, key, value)

    db.commit()
    db.refresh(fertilizer)

    return fertilizer


@router.delete("/{fertilizer_id}")
def delete_fertilizer(
    fertilizer_id: int,
    db: Session = Depends(get_db)
):
    fertilizer = db.query(Fertilizers).filter(
        Fertilizers.id == fertilizer_id
    ).first()

    if fertilizer is None:
        raise HTTPException(status_code=404, detail="Fertilizer not found")

    db.delete(fertilizer)
    db.commit()

    return {"message": "Fertilizer deleted successfully"}