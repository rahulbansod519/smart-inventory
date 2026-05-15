# pyrefly: ignore [missing-import]
from sqlalchemy.orm import Session

from . import models, schemas

def get_asset(db: Session, asset_id: int):
    return db.query(models.AssetModel).filter(models.AssetModel.id == asset_id).first()

def get_assets(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.AssetModel).offset(skip).limit(limit).all()


def create_asset(db: Session, asset: schemas.AssetCreate):
    db_asset = models.AssetModel(**asset.model_dump())
    db.add(db_asset)
    db.commit()
    db.refresh(db_asset)
    return db_asset


def delete_asset(db: Session, asset_id: int):
    db_asset = db.query(models.AssetModel).filter(models.AssetModel.id == asset_id).first()
    if db_asset:
        db.delete(db_asset)
        db.commit()
    return db_asset


def update_Asset(db: Session, asset_id: int, updated_asset: schemas.AssetUpdate):
    db_asset = db.query(models.AssetModel).filter(models.AssetModel.id == asset_id).first()
    if db_asset:
        update_dict = updated_asset.model_dump(exclude_unset=True)
        for key, value in update_dict.items():
            setattr(db_asset, key, value)
        db.commit()
        db.refresh(db_asset)
    return db_asset  