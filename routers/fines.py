from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from datetime import datetime

from database import SessionLocal
from models import Fine

router = APIRouter(prefix="/fines", tags=["Fines"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/{fine_id}/pay")
def pay_fine(fine_id: int, db: Session = Depends(get_db)):
    fine = db.query(Fine).filter(Fine.id == fine_id).first()

    if not fine:
        raise HTTPException(status_code=404, detail="Fine not found")

    if fine.paid_at is not None:
        raise HTTPException(status_code=400, detail="Fine already paid")

    fine.paid_at = datetime.utcnow()
    db.commit()

    return {"message": "Fine paid successfully"}

