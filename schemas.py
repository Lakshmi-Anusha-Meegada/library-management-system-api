from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class BookCreate(BaseModel):
    isbn: str
    title: str
    author: str
    category: str
    total_copies: int
    available_copies: int

class BookResponse(BookCreate):
    id: int
    status: str

    class Config:
        orm_mode = True

class MemberCreate(BaseModel):
    name: str
    email: str
    membership_number: str

class MemberResponse(MemberCreate):
    id: int
    status: str

    class Config:
        orm_mode = True

class TransactionResponse(BaseModel):
    id: int
    book_id: int
    member_id: int
    borrowed_at: datetime
    due_date: datetime
    returned_at: Optional[datetime]
    status: str

    class Config:
        orm_mode = True

class FineResponse(BaseModel):
    id: int
    member_id: int
    transaction_id: int
    amount: float
    paid_at: Optional[datetime]

    class Config:
        orm_mode = True
