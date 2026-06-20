# creating a class for product
from pydantic import BaseModel


class Product(BaseModel):
    id: int
    name: str
    category: str
    price: float
    rating: float