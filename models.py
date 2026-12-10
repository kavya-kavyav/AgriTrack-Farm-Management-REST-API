

from database import Base
from sqlalchemy import Column,Integer,String,Date,Float,ForeignKey
from pydantic import BaseModel, Field

class Farmers(Base):
    __tablename__ = "Farmers"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    ph_no = Column(String(10), nullable=False)   
    village = Column(String(100), nullable=False)
    district = Column(String(100),nullable=False)
    state = Column(String(100),nullable=False)
    
class Crops(Base):
    __tablename__ = "Crops"
    id = Column(Integer, primary_key=True, index=True)
    farmer_id = Column(Integer, ForeignKey("Farmers.id",ondelete="CASCADE"),nullable=False)
    crop_name = Column(String(100), nullable=False)
    land_area = Column(Float, nullable=False)
    planting_date = Column(Date, nullable=False)
    harvest_date = Column(Date, nullable=False)
    status = Column(String(30), default="Growing")
    
class Fertilizers(Base):
    __tablename__ = "Fertilizers"

    id = Column(Integer, primary_key=True, index=True)
    crop_id = Column(Integer, ForeignKey("Crops.id"), nullable=False)
    fertilizer_name = Column(String(100), nullable=False)
    quantity = Column(Float, nullable=False)
    price = Column(Float, nullable=False)
    
class Harvests(Base):
    __tablename__ = "Harvests"

    id = Column(Integer, primary_key=True, index=True)
    crop_id = Column(Integer, ForeignKey("Crops.id"), nullable=False)
    quantity = Column(Float, nullable=False)
    harvest_date = Column(Date, nullable=False)
    revenue = Column(Float, nullable=False)
    