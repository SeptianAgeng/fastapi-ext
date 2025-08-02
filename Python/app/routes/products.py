from fastapi import APIRouter,HTTPException
from app.schema import Product

product_router = APIRouter(prefix="/products",tags=["Products"])                  

products = [
    Product(id=1, name="Laptop", price=999.99, description="A high-performance laptop", category="Electronics"),
    Product(id=2, name="Smartphone", price=499.99, description="A latest model smartphone", category="Electronics"),
    Product(id=3, name="Coffee Maker", price=79.99, description="A programmable coffee maker", category="Home Appliances"),
]   

@product_router.get("/", response_model=list[Product])
def get_products():
    return products

@product_router.get("/{product_id}", response_model=Product)
def get_product(product_id: int):
    product = None
    for p in products:
        if p.id == product_id:
            product = p
            break
    if product is None:
        return HTTPException (status_code = "404", detail="Product not found")
    return product

@product_router.post("/", response_model=Product)
def create_product(product: Product):
    new_id = max(p.id for p in products) + 1 if products else 1
    product.id = new_id
    products.append(product)
    return product  

@product_router.patch("/{product_id}", response_model=Product)
def update_product(product_id: int, product: Product):      
    for index, p in enumerate(products):
        if p.id == product_id:
            products[index] = product
            products[index].id = product_id     
            return products[index]
    raise HTTPException(status_code= "404", detail="Product not found")

# @product_router.delete("/{product_id}")
# def delete_product(product_id: int):        
#     for index, p in enumerate(products):
#         if p.id == product_id:
#             del products[index]
#             return {"message": "Product deleted successfully"}
#         else :
#             return HTTPException (status_code = "404", detail="Product not found")
#     raise HTTPException(status_code= "404", detail="Product not found")

@product_router.delete("/{product_id}")
def delete_product(product_id: int):
    for index, p in enumerate(products):
        if p.id == product_id:
            del products[index]
            return {"message": "Product deleted successfully"}
    raise HTTPException(status_code=404, detail="Product not found")


