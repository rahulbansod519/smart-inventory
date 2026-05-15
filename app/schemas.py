from pydantic import BaseModel
from typing import Optional

class AssetBase(BaseModel):
    id: int
    name: str
    serial_number: str
    category: str
    is_active: bool = True
    value: Optional[float] = None

class AssetCreate(AssetBase):
    id: int

class AssetResponse(AssetBase):
    id: int
    class config:
        from_attributes = True

class AssetUpdate(BaseModel):
    name: Optional[str] = None
    serial_number: Optional[str] = None
    category: Optional[str] = None
    is_active: Optional[bool] = None
    value: Optional[float] = None
    
