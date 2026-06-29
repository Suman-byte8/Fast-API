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
