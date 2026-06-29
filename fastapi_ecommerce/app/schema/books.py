from pydantic import BaseModel

class BookBase(BaseModel):
    title: str
    author: str
    price: float

class BookCreate(BookBase):
    pass

class Book(BookBase):
    id: int

    class Config:
        orm_mode = True          # Pydantic v1 # With orm_mode = True, Pydantic knows how to read attributes from SQLAlchemy ORM objects.
        from_attributes = True   # Pydantic v2 # Read values from object attributes instead of only dictionaries.