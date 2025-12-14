from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import SessionLocal
from models import Book, BookStatus
from schemas import BookCreate, BookResponse

router = APIRouter(prefix="/books", tags=["Books"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=BookResponse)
def create_book(book: BookCreate, db: Session = Depends(get_db)):
    new_book = Book(
        isbn=book.isbn,
        title=book.title,
        author=book.author,
        category=book.category,
        total_copies=book.total_copies,
        available_copies=book.available_copies,
        status=BookStatus.available
    )
    db.add(new_book)
    db.commit()
    db.refresh(new_book)
    return new_book

@router.get("/", response_model=list[BookResponse])
def get_all_books(db: Session = Depends(get_db)):
    return db.query(Book).all()

@router.get("/available", response_model=list[BookResponse])
def get_available_books(db: Session = Depends(get_db)):
    return db.query(Book).filter(Book.status == BookStatus.available).all()
