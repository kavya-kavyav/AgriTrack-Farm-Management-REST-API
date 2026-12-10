from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from datetime import date

from dependencies import get_db
from models import Crops, Farmers

router = APIRouter(prefix="/crops", tags=["Crops"])


class CropCreate(BaseModel):
    farmer_id: int
    crop_name: str
    land_area: float
    planting_date: date
    harvest_date: date
    status: str = "Growing"


@router.post("/")
def create_crop(data: CropCreate, db: Session = Depends(get_db)):
    farmer = db.query(Farmers).filter(
        Farmers.id == data.farmer_id
    ).first()

    if farmer is None:
        raise HTTPException(status_code=404, detail="Farmer not found")

    crop = Crops(**data.model_dump())
    db.add(crop)
    db.commit()
    db.refresh(crop)

    return crop


@router.get("/")
def get_crops(db: Session = Depends(get_db)):
    return db.query(Crops).all()


@router.get("/{crop_id}")
def get_crop(crop_id: int, db: Session = Depends(get_db)):
    crop = db.query(Crops).filter(Crops.id == crop_id).first()

    if crop is None:
        raise HTTPException(status_code=404, detail="Crop not found")

    return crop


@router.put("/{crop_id}")
def update_crop(
    crop_id: int,
    data: CropCreate,
    db: Session = Depends(get_db)
):
    crop = db.query(Crops).filter(Crops.id == crop_id).first()

    if crop is None:
        raise HTTPException(status_code=404, detail="Crop not found")

    farmer = db.query(Farmers).filter(
        Farmers.id == data.farmer_id
    ).first()

    if farmer is None:
        raise HTTPException(status_code=404, detail="Farmer not found")

    for key, value in data.model_dump().items():
        setattr(crop, key, value)

    db.commit()
    db.refresh(crop)

    return crop


@router.delete("/{crop_id}")
def delete_crop(crop_id: int, db: Session = Depends(get_db)):
    crop = db.query(Crops).filter(Crops.id == crop_id).first()

    if crop is None:
        raise HTTPException(status_code=404, detail="Crop not found")

    db.delete(crop)
    db.commit()

    return {"message": "Crop deleted successfully"}