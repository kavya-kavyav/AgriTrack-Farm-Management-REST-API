from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel, Field

from dependencies import get_db
from models import Farmers

router = APIRouter(prefix="/farmers", tags=["Farmers"])


class FarmerCreate(BaseModel):
    name: str
    ph_no: str = Field(pattern=r"^\d{10}$")
    village: str
    district: str
    state: str


@router.post("/")
def create_farmer(data: FarmerCreate, db: Session = Depends(get_db)):
    farmer = Farmers(**data.model_dump())
    db.add(farmer)
    db.commit()
    db.refresh(farmer)
    return farmer


@router.get("/")
def get_farmers(db: Session = Depends(get_db)):
    return db.query(Farmers).all()


@router.get("/{farmer_id}")
def get_farmer(farmer_id: int, db: Session = Depends(get_db)):
    farmer = db.query(Farmers).filter(Farmers.id == farmer_id).first()

    if farmer is None:
        raise HTTPException(status_code=404, detail="Farmer not found")

    return farmer


@router.put("/{farmer_id}")
def update_farmer(
    farmer_id: int,
    data: FarmerCreate,
    db: Session = Depends(get_db)
):
    farmer = db.query(Farmers).filter(Farmers.id == farmer_id).first()

    if farmer is None:
        raise HTTPException(status_code=404, detail="Farmer not found")

    for key, value in data.model_dump().items():
        setattr(farmer, key, value)

    db.commit()
    db.refresh(farmer)
    return farmer


@router.delete("/{farmer_id}")
def delete_farmer(farmer_id: int, db: Session = Depends(get_db)):
    farmer = db.query(Farmers).filter(Farmers.id == farmer_id).first()

    if farmer is None:
        raise HTTPException(status_code=404, detail="Farmer not found")

    db.delete(farmer)
    db.commit()

    return {"message": "Farmer deleted successfully"}