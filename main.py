from fastapi import FastAPI, HTTPException
from sqlmodel import SQLModel
from models import Product
from database import engine
import crud

app = FastAPI()

SQLModel.metadata.create_all(engine)

@app.post("/products")
def create(product: Product):
    return crud.create_product(product)

@app.get("/products")
def read_all():
    return crud.get_products()

@app.get("/products/{id}")
def read_one(id: int):
    product = crud.get_product(id)
    if not product:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return product

@app.put("/products/{id}")
def update(id: int, product: Product):
    updated = crud.update_product(id, product)
    if not updated:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return updated

@app.delete("/products/{id}")
def delete(id: int):
    deleted = crud.delete_product(id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return {"mensaje": "Producto eliminado"}