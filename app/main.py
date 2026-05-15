# pyrefly: ignore [missing-import]
from fastapi import FastAPI, Depends, HTTPException, status
# pyrefly: ignore [missing-import]
from fastapi.middleware.cors import CORSMiddleware
# pyrefly: ignore [missing-import]
from sqlalchemy.orm import Session
from typing import List
from . import models, schemas, crud, database

models.Base.metadata.create_all(bind=database.engine)

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],             # This says "Allow ANY website to access this API"
    allow_credentials=True,
    allow_methods=["*"],             # Allow GET, POST, PUT, DELETE, etc.
    allow_headers=["*"],             # Allow all headers
)

def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/assets", response_model=schemas.AssetResponse, status_code=status.HTTP_201_CREATED)
async def create_asset(asset: schemas.AssetCreate, db:Session = Depends(get_db)):
    existing = crud.get_asset(db, asset.id)
    if existing:
        raise HTTPException(
            status_code=400,
            detail=f"Asset with ID {asset.id} already exists"
        )
    return crud.create_asset(db=db, asset=asset)

@app.get("/assets", response_model=List[schemas.AssetResponse])
def read_assets(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.get_assets(db, skip=skip, limit=limit)

@app.get("/assets/{asset_id}", response_model=schemas.AssetResponse)
def read_asset(asset_id: int, db: Session = Depends(get_db)):
    db_asset = crud.get_asset(db, asset_id=asset_id)
    if db_asset is None:
        raise HTTPException(status_code=404, detail="Asset not found")
    return db_asset

@app.patch("/assets/{asset_id}", response_model=schemas.AssetResponse)
def patch_asset(asset_id: int, update_data: schemas.AssetUpdate, db: Session = Depends(get_db)):
    db_asset = crud.get_asset(db, asset_id=asset_id)
    if not db_asset:
        raise HTTPException(status_code=404, detail="Asset not found")
    return crud.update_asset(db, asset_id=asset_id, update_data=update_data)

@app.delete("/assets/{asset_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_asset(asset_id: int, db: Session = Depends(get_db)):
    db_asset = crud.get_asset(db, asset_id=asset_id)
    if not db_asset:
        raise HTTPException(status_code=404, detail="Asset not found")
    crud.delete_asset(db, asset_id=asset_id)
    return None

    