from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from datetime import datetime, timedelta

from database import SessionLocal
from models import (
    Book,
    BookStatus,
    Member,
    MemberStatus,
    Transaction,
    TransactionStatus,
    Fine
)

router = APIRouter(prefix="/transactions", tags=["Transactions"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/borrow")
def borrow_book(book_id: int, member_id: int, db: Session = Depends(get_db)):

    # 1️⃣ Check member exists
    member = db.query(Member).filter(Member.id == member_id).first()
    if not member:
        raise HTTPException(status_code=404, detail="Member not found")

    # 2️⃣ Check member status
    if member.status != MemberStatus.active:
        raise HTTPException(status_code=403, detail="Member is suspended")

    # 3️⃣ Check unpaid fines
    unpaid_fines = db.query(Fine).filter(
        Fine.member_id == member_id,
        Fine.paid_at == None
    ).first()
    if unpaid_fines:
        raise HTTPException(status_code=403, detail="Member has unpaid fines")

    # 4️⃣ Check active borrowed books count
    active_transactions = db.query(Transaction).filter(
        Transaction.member_id == member_id,
        Transaction.status == TransactionStatus.active
    ).count()

    if active_transactions >= 3:
        raise HTTPException(
            status_code=403,
            detail="Borrowing limit reached (max 3 books)"
        )

    # 5️⃣ Check book exists
    book = db.query(Book).filter(Book.id == book_id).first()
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")

    # 6️⃣ Check book availability
    if book.status != BookStatus.available or book.available_copies <= 0:
        raise HTTPException(status_code=403, detail="Book is not available")

    # 7️⃣ Create transaction
    borrowed_at = datetime.utcnow()
    due_date = borrowed_at + timedelta(days=14)

    transaction = Transaction(
        book_id=book_id,
        member_id=member_id,
        borrowed_at=borrowed_at,
        due_date=due_date,
        status=TransactionStatus.active
    )

    # 8️⃣ Update book data
    book.available_copies -= 1
    if book.available_copies == 0:
        book.status = BookStatus.borrowed

    db.add(transaction)
    db.commit()
    db.refresh(transaction)

    return {
        "message": "Book borrowed successfully",
        "transaction_id": transaction.id,
        "due_date": transaction.due_date
    }

@router.post("/{transaction_id}/return")
def return_book(transaction_id: int, db: Session = Depends(get_db)):

    # 1️⃣ Get transaction
    transaction = db.query(Transaction).filter(
        Transaction.id == transaction_id
    ).first()

    if not transaction:
        raise HTTPException(status_code=404, detail="Transaction not found")

    # 2️⃣ Check if already returned
    if transaction.status == TransactionStatus.returned:
        raise HTTPException(status_code=400, detail="Book already returned")

    # 3️⃣ Get related book
    book = db.query(Book).filter(Book.id == transaction.book_id).first()

    # 4️⃣ Mark return date
    transaction.returned_at = datetime.utcnow()

    # 5️⃣ Check overdue
    if transaction.returned_at > transaction.due_date:
        transaction.status = TransactionStatus.overdue
    else:
        transaction.status = TransactionStatus.returned

    # 6️⃣ Update book availability
    book.available_copies += 1
    book.status = BookStatus.available

    db.commit()

    return {
        "message": "Book returned successfully",
        "transaction_id": transaction.id,
        "returned_at": transaction.returned_at,
        "status": transaction.status
    }

@router.get("/overdue")
def get_overdue_transactions(db: Session = Depends(get_db)):
    today = datetime.utcnow()

    overdue_transactions = db.query(Transaction).filter(
        Transaction.due_date < today,
        Transaction.status == TransactionStatus.active
    ).all()

    return overdue_transactions
