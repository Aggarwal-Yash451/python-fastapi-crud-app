from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from models import Product
from database import session, engine
import database_models
from sqlalchemy.orm import Session

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins = ["http://localhost:3000"],
    allow_methods = ["*"]
)

database_models.Base.metadata.create_all(bind=engine)

products = [
    Product(id=1 , name="Phone" , price=99 , quantity=10 , description="This is a phone"),
    Product(id=2 , name="Car" , price=999 , quantity=2 , description="This is a car"),
    Product(id=3 , name="Shirt" , price=9.99 , quantity=100 , description="This is a checked shirt"),
    Product(id=4 , name="Jacket" , price=19.99 , quantity=10 , description="This is a winter jacket"),
    Product(id=5 , name="Blanket" , price=29.99 , quantity=11 , description="This is a big blanket")
]

def get_db():
    db = session()

    try:
        yield db
    
    finally:
        db.close()

def init_db():
    db = session()
    count = db.query(database_models.Product).count

    if count == 0:
        for product in products:
            db.add(database_models.Product(**product.model_dump()))

    db.commit()

init_db()

@app.get("/")
def greet():
    return "Welcome screen"

@app.get("/products")
def get_all_products(db: Session = Depends(get_db)):
    db_products = db.query(database_models.Product).all()
    return db_products

@app.get("/products/{id}")
def get_product_by_id(id: int , db: Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    
    if db_product:
        return db_product
    return "Product not found"

@app.post("/products")
def add_product(product: Product , db: Session = Depends(get_db)):
    db.add(database_models.Product(**product.model_dump()))
    db.commit()
    return f"Product added success:\n Updated List: {product}"


@app.put("/products/{id}")
def update_product(id: int , product: Product, db: Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    
    if db_product:
        db_product.name = product.name
        db_product.description = product.description
        db_product.price = product.price
        db_product.quantity = product.quantity

        db.commit()
        return "Updated product success"
        
    else: 
        return "Product not found"

@app.delete("/products/{id}")
def delete_product(id: int , db: Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if db_product:
        db.delete(db_product)
        db.commit()
        return f"Product deleted success! \n Deleted product: {db_product}"
    
    return "Product not found"