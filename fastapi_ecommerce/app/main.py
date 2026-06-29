from app.services.books import delete_book
from app.services.books import update_book
from app.services.books import get_book_by_id
from fastapi import FastAPI, HTTPException, Query, Depends
from app.services.products import get_all_products
from app.schema.product import Product
from app.services.books import create_book, get_all_books
from app.schema.books import BookCreate, Book
import json
from db.db import get_db
from sqlalchemy.orm import Session


app = FastAPI()

# static route
@app.get('/')
def root ():
    return {"message": "Welcome to FastAPI E-commerce!"}

# route to get all items from products.json
@app.get('/items')
def read_item():
    return get_all_products()

# route to get products with Queries
@app.get("/products") # GET /products?name=t-shirt HTTP/1.1
def list_products(
    name : str = Query(default=None, min_length=1, max_length=50, description="The name of the product to search for",),
    sort_by_price: bool = Query(default=False, description = "Sort products by price"),
    order : str = Query(default="asc", description="Sort order: 'asc' for ascending, 'desc' for descending"),
    limit: int = Query(default=10, ge=1, le=100, description="Limit the number of products returned"), # ge -> greater than or equal to, le -> less than or equal to
    offest: int = Query(default = 0, ge= 0, description = "Pagination Offset") # offset -> pagination
):

    products = get_all_products()

    if name:
        products = [product for product in products if name.lower() in product.get("name", "").lower()]

    if not products:
        raise HTTPException(status_code=404, detail="No products found with the specified name")

    if sort_by_price:
        reverse = order == "desc"
        products = sorted(products, key = lambda p:p.get("price", 0), reverse=reverse)

    products = products[offest:offest+limit]

    return {"total": len(products), "products": products}

# dynamic routes
@app.get("/product/{product_id}")
def get_produdtc_by_id(product_id:int):
    products = get_all_products()

    for product in products :
        if product["id"] == product_id:
            return product

    raise HTTPException(status_code = "404", detail= "Product not found")



# post route to create a new product
@app.post("/products", status_code=201)
def create_product(product: Product):
    products = get_all_products()

    # check if product with the same id already exists
    for existing_product in products:
        if existing_product["id"]== product.id:
            raise HTTPException(status_code=400, detail="Product with the same ID already exists")
    
    # add the new product to the list
    products.append(product.dict())

    # save the updated products list to the JSON file
    with open("services/products.json", "w") as f:
        json.dump(products, f, indent=4)
    return {"message": "Product created successfully", "product": product.dict()}

# delete route to delete a product by id
@app.delete("/products/{product_id}")
def delete_product(product_id: int):
    products = get_all_products()

    for product in products:
        if product["id"] == product_id:
            products.remove(product)

            with open("services/products.json", "w") as f:
                json.dump(products, f, indent=4)
            return {"message": "Product deleted successfully"}
    
    raise HTTPException(status_code=404, detail="Product not found")

# put route to update a product by id
@app.put("/products/{product_id}")
def update_product(product_id:int, updated_product: Product):
    products = get_all_products()

    for index, product in enumerate(products):
        if product["id"] == product_id:
            products[index] = updated_product.dict()

            with open("services/products.json", "w") as f:
                json.dump(products, f, indent = 4)
            return {"message": "Product updated successfully", "product": updated_product.dict()}
        
    raise HTTPException(status_code=404, detail="Product not found")


# books routes

# get all books
@app.get("/books/", response_model=list[Book])
def read_books(db: Session = Depends(get_db)):
    return get_all_books(db)

# create a new book
@app.post("/books/", response_model=Book)
def create_book_route(book: BookCreate, db: Session = Depends(get_db)):
    return create_book(db, book)

# get book by id
@app.get("/books/{book_id}", response_model=Book)
def get_book_by_id_route(book_id: int, db: Session = Depends(get_db)):
    book_query_set = get_book_by_id(db, book_id)
    if not book_query_set:
        raise HTTPException(status_code=404, detail="Book not found")
    return book_query_set

# update book
@app.put("/books/{book_id}", response_model=Book)
def update_book_route(book_id: int, book: BookCreate, db: Session = Depends(get_db),):
    updated_book = update_book(db, book_id, book)
    if not updated_book:
        raise HTTPException(status_code=404, detail="Book not found")
    return updated_book
    
# delete book
@app.delete("/books/{book_id}", status_code=204)
def delete_book_route(book_id: int, db: Session = Depends(get_db)):
    deleted_book = delete_book(db, book_id)
    if not deleted_book:
        raise HTTPException(status_code=404, detail="Book not found")
    return {"message": "Book deleted successfully"}
