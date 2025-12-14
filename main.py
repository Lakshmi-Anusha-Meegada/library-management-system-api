from fastapi import FastAPI
from database import engine
import models
from routers import books
from routers import members
from routers import transactions
from routers import fines


app = FastAPI(title="Library Management System")

# create database tables
models.Base.metadata.create_all(bind=engine)

# register routers
app.include_router(books.router)

app.include_router(members.router)

app.include_router(transactions.router)

app.include_router(fines.router)

@app.get("/")
def home():
    return {"message": "Library API is running"}
