from sqlalchemy import Column, Integer, String, Enum, ForeignKey, DateTime, Float
from sqlalchemy.orm import relationship
from database import Base
import enum
from datetime import datetime

class BookStatus(enum.Enum):
    available = "available"
    borrowed = "borrowed"
    reserved = "reserved"
    maintenance = "maintenance"

class Book(Base):
    __tablename__ = "books"

    id = Column(Integer, primary_key=True, index=True)
    isbn = Column(String, unique=True, index=True)
    title = Column(String)
    author = Column(String)
    category = Column(String)

    status = Column(Enum(BookStatus), default=BookStatus.available)

    total_copies = Column(Integer)
    available_copies = Column(Integer)

class MemberStatus(enum.Enum):
    active = "active"
    suspended = "suspended"


class Member(Base):
    __tablename__ = "members"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    email = Column(String, unique=True, index=True)
    membership_number = Column(String, unique=True, index=True)

    status = Column(Enum(MemberStatus), default=MemberStatus.active)


class TransactionStatus(enum.Enum):
    active = "active"
    returned = "returned"
    overdue = "overdue"


class Transaction(Base):
    __tablename__ = "transactions"

    id = Column(Integer, primary_key=True, index=True)

    book_id = Column(Integer, ForeignKey("books.id"))
    member_id = Column(Integer, ForeignKey("members.id"))

    borrowed_at = Column(DateTime, default=datetime.utcnow)
    due_date = Column(DateTime)
    returned_at = Column(DateTime, nullable=True)

    status = Column(Enum(TransactionStatus), default=TransactionStatus.active)

    book = relationship("Book")
    member = relationship("Member")


class Fine(Base):
    __tablename__ = "fines"

    id = Column(Integer, primary_key=True, index=True)

    member_id = Column(Integer, ForeignKey("members.id"))
    transaction_id = Column(Integer, ForeignKey("transactions.id"))

    amount = Column(Float)
    paid_at = Column(DateTime, nullable=True)

    member = relationship("Member")
    transaction = relationship("Transaction")
