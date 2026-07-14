from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from database import *
from models import *
from schemas import *
import user_service

Base.metadata.create_all(bind= engine)

app = FastAPI()

@app.get("/")
def home():
    return {
        "message": "API đang chạy"
    }

@app.get("/books", response_model= list[BookResponse])
def get_books(db: Session = Depends(get_db)):
    return user_service.get_books(db)

@app.get("/books/search", response_model=list[BookResponse])
def search_book(keyword: str, db: Session = Depends(get_db)):
    return user_service.search_book(keyword, db)


@app.get("/books/sort", response_model=list[BookResponse])
def sort_book(order: str = "desc", db: Session = Depends(get_db)):
    return user_service.sort_book(order, db)

@app.get("/books/{book_id}", response_model=BookResponse)
def get_book(book_id: int, db: Session = Depends(get_db)):
    return user_service.get_book(book_id, db)


@app.post("/books", response_model=BookResponse)
def create_book(book: BookCreate, db: Session = Depends(get_db)):
    return user_service.create_book(book, db)


@app.put("/books/{book_id}", response_model=BookResponse)
def update_book(book_id: int, book: BookCreate, db: Session = Depends(get_db)):
    return user_service.update_book(book_id, book, db)


@app.delete("/books/{book_id}")
def delete_book(book_id: int, db: Session = Depends(get_db)):
    return user_service.delete_book(book_id, db)



