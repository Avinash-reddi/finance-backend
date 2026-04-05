from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..database import SessionLocal
from app import crud, schemas

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/")
def create(txn: schemas.TransactionCreate, db: Session = Depends(get_db)):
    return crud.create_transaction(db, txn)

@router.get("/")
def read_all(db: Session = Depends(get_db)):
    return crud.get_transactions(db)

@router.delete("/{txn_id}")
def delete(txn_id: int, db: Session = Depends(get_db)):
    return crud.delete_transaction(db, txn_id)