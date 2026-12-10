from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from datetime import date

from dependencies import get_db
from models import Harvests, Crops

router = APIRouter(prefix="/harvests", tags=["Harvests"])


class HarvestCreate(BaseModel):
    crop_id: int
    quantity: float
    harvest_date: date
    revenue: float


@router.post("/")
def create_harvest(data: HarvestCreate, db: Session = Depends(get_db)):
    crop = db.query(Crops).filter(Crops.id == data.crop_id).first()

    if crop is None:
        raise HTTPException(status_code=404, detail="Crop not found")

    harvest = Harvests(**data.model_dump())
    db.add(harvest)
    db.commit()
    db.refresh(harvest)

    return harvest


@router.get("/")
def get_harvests(db: Session = Depends(get_db)):
    return db.query(Harvests).all()


@router.get("/{harvest_id}")
def get_harvest(harvest_id: int, db: Session = Depends(get_db)):
    harvest = db.query(Harvests).filter(
        Harvests.id == harvest_id
    ).first()

    if harvest is None:
        raise HTTPException(status_code=404, detail="Harvest not found")

    return harvest


@router.put("/{harvest_id}")
def update_harvest(
    harvest_id: int,
    data: HarvestCreate,
    db: Session = Depends(get_db)
):
    harvest = db.query(Harvests).filter(
        Harvests.id == harvest_id
    ).first()

    if harvest is None:
        raise HTTPException(status_code=404, detail="Harvest not found")

    crop = db.query(Crops).filter(Crops.id == data.crop_id).first()

    if crop is None:
        raise HTTPException(status_code=404, detail="Crop not found")

    for key, value in data.model_dump().items():
        setattr(harvest, key, value)

    db.commit()
    db.refresh(harvest)

    return harvest


@router.delete("/{harvest_id}")
def delete_harvest(harvest_id: int, db: Session = Depends(get_db)):
    harvest = db.query(Harvests).filter(
        Harvests.id == harvest_id
    ).first()

    if harvest is None:
        raise HTTPException(status_code=404, detail="Harvest not found")

    db.delete(harvest)
    db.commit()

    return {"message": "Harvest deleted successfully"}