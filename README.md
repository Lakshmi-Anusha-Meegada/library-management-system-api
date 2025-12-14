# 📚 Library Management System API

A RESTful Library Management System built using **FastAPI** and **SQLAlchemy**.
This API manages books, members, borrowing transactions, overdue tracking, and fines.

---

## 🚀 Features

### 📘 Books
- Create books
- List all books
- List available books
- Automatic status management (available / borrowed)

### 👤 Members
- Create members
- View members
- Members are automatically blocked if suspended

### 🔄 Transactions
- Borrow books
- Return books
- Enforces borrowing limits (max 3 books per member)
- Prevents borrowing if fines are unpaid

### 💰 Fines & Overdue
- 14-day loan period
- $0.50 per day overdue fine
- View overdue transactions
- Pay fines
- Members with unpaid fines cannot borrow

---

## 🛠️ Tech Stack

- **Backend**: FastAPI
- **Database**: SQLite
- **ORM**: SQLAlchemy
- **API Docs**: Swagger UI
- **Language**: Python 3.10+

---

## ⚙️ Setup Instructions

### 1️⃣ Clone Repository
```bash
git clone <your-github-repo-url>
cd library_management_api
