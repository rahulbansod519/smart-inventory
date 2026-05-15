# pyrefly: ignore [missing-import]
from sqlalchemy import Column, Integer, String, Boolean, Float, Date
from .database import Base


class AssetModel(Base):
    __tablename__ = "assets"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    serial_number = Column(String, unique=True, index=True)
    category = Column(String)
    is_active = Column(Boolean, default=True)
    value = Column(Float, nullable=True)


