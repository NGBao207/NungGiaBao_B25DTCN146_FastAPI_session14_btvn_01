from models import MenuBooks
from schemas import BookCreate
from fastapi import HTTPException, status
from sqlalchemy.orm import Session

def get_books(db: Session):
    return db.query(MenuBooks).all()

def get_book(book_id: int, db: Session):
    check = db.query(MenuBooks).filter(MenuBooks.id == book_id).first()

    if not check:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Không tìm thấy sách")
    
    return check

def create_book(book: BookCreate, db: Session):
    new_book = MenuBooks(
        title= book.title,
        author= book.author,
        category= book.category
    )

    db.add(new_book)
    db.commit()
    db.refresh(new_book)

    return new_book


def update_book(book_id: int, data: BookCreate, db:Session):
    book = db.query(MenuBooks).filter(MenuBooks.id == book_id).first()

    if not book:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Không tìm thấy sách")
    
    book.title = data.title
    book.author = data.author
    book.category = data.category

    db.commit()
    db.refresh(book)

    return book


def delete_book(book_id: int, db: Session):
    book = db.query(MenuBooks).filter(MenuBooks.id == book_id).first()

    if not book:
        raise HTTPException( status_code=status.HTTP_404_NOT_FOUND, detail="Không tìm thấy sách")

    db.delete(book)
    db.commit()

    return {"message": "Xóa sách thành công"}


def search_book(keyword: str, db: Session):
    book = db.query(MenuBooks).filter(MenuBooks.title.like(f"%{keyword}%")).all()
    if not book:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail= "Không tìm thấy sách")
    
    return book


def sort_book(order: str, db: Session):
    if order == "asc":
        return db.query(MenuBooks).order_by(MenuBooks.category.asc()).all()

    return db.query(MenuBooks).order_by(MenuBooks.category.desc()).all()