from fastapi import FastAPI, HTTPException, Query
from services.products import get_all_products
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

