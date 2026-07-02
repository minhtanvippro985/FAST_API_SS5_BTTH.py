from pydantic import BaseModel , Field
from fastapi import FastAPI,status,HTTPException

class ProductCreate(BaseModel):
    name: str = Field(..., min_length=1)
    price: float = Field(..., gt=0)


app = FastAPI()

products = [
    {"id": 1, "name": "Keyboard", "price": 500000},
    {"id": 2, "name": "Mouse", "price": 300000}
]




@app.post("/products", status_code=status.HTTP_201_CREATED)
def create_product(product_: ProductCreate):
    max_id = 0    
    for product in products:
        if product["id"] > max_id:
            max_id = product["id"]
            
    next_id = max_id + 1
    
    new_product = product_.model_dump()
    new_product["id"] = next_id
    products.append(new_product)
    
    return new_product


@app.get("/products")
def get_products():
    return products



@app.delete("/products/{product_id}")
def delete_product(product_id: int):
    found = None
    
    for index, item in enumerate(products):
        if item["id"] == product_id:
            found = index
            break         
    if found is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail="Product not found"
        )        
    deleted_product = products.pop(found)    
    return {"message": "Deleted successfully", "product": deleted_product}