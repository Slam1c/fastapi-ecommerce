from sqlmodel import Session, select
from models import Product
from database import engine

def create_product(product):
    with Session(engine) as session:
        session.add(product)
        session.commit()
        session.refresh(product)
        return product

def get_products():
    with Session(engine) as session:
        return session.exec(select(Product)).all()

def get_product(id):
    with Session(engine) as session:
        return session.get(Product, id)

def update_product(id, data):
    with Session(engine) as session:
        product = session.get(Product, id)
        if not product:
            return None
        for key, value in data.dict(exclude_unset=True).items():
            setattr(product, key, value)
        session.commit()
        session.refresh(product)
        return product

def delete_product(id):
    with Session(engine) as session:
        product = session.get(Product, id)
        if not product:
            return None
        session.delete(product)
        session.commit()
        return product