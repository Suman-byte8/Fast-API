from fastapi import HTTPException
from app.models.models import Book
from sqlalchemy.orm import Session
from app.schema.books import BookCreate


def create_book(db: Session, data: BookCreate):
    book_instance = Book(**data.model_dump())
    db.add(book_instance)
    db.commit()
    db.refresh(book_instance)
    return book_instance

# function to get all books

def get_all_books(db: Session):
    return db.query(Book).all()

# function to get book by id

def get_book_by_id(db: Session, book_id: int):
    book = db.query(Book).filter(Book.id == book_id).first()
    return book

# update book

def update_book(db: Session, book_id: int, data: BookCreate):
    book = get_book_by_id(db, book_id)
    if not book:
        return None
    book.title = data.title
    book.author = data.author
    book.price = data.price
    db.commit()
    db.refresh(book)
    return book

# delete book

def delete_book(db:Session, id:int):
    book = get_book_by_id(db, id)
    if not book:
        return None
    db.delete(book)
    db.commit()
    return book