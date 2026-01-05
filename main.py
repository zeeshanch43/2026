from fastapi import FastAPI
from models import products as Product
from database import session
import database_models


app = FastAPI()

database_models.Base.metadata.create_all(bind=database_models.engine)

@app.get("/")
def greet():
    return "Hello, World!"

products= [
    Product(id=1, name="Laptop", description="A high-performance laptop", price=999.99, quantity=10),
    Product(id=2, name="Smartphone", description="A latest model smartphone", price=699.99, quantity=25),
    Product(id=3, name="Headphones", description="Noise-cancelling headphones", price=199.99, quantity=50)]
@app.get("/products/")
def get_products():
    db=session()
    db.query()
    return products


@app.get("/product/{product_id}")
def get_product_by_id(product_id: int = 1):
    for p in products:
        if p.id == product_id:
            return vars(p)
    return {"error": "Product not found"}



@app.post("/product")
def add_product(product:Product):
    products.append(product)
    return product

@app.put("/product")
def update_product(id:int,product:Product):
    for i in range(len(products)):
        if products[i].id == id:
            products[i] = product
            return "product updated"
        
    return "no product found"
    
@app.delete("/Product")
def delete_product(id:int):
    for i in range(len(products)):
        if products[i].id == id:
            del products[i]
            return "product deleted"
    
    return "no product found"
            