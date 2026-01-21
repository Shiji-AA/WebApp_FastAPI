from fastapi import FastAPI,Depends,HTTPException
from models import ProductSchema,UserRegister, UserLogin
from utils import hash_password, verify_password
from database import session,engine
import database_models
from sqlalchemy.orm import Session
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI() 
database_models.Base.metadata.create_all(bind=engine)   

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:4000"], 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],    
)
def get_db():
    db = session()
    try:
        yield db
    finally:
        db.close()  

@app.get("/")
def greet():
    return {"message": "Hello FastAPI"}

# ToAddProduct
@app.post("/product")
def add_product(product: ProductSchema, db: Session = Depends(get_db)):
    #2parameters product and db , oro work cheyyan oro Session
    db_product = database_models.ProductModel(**product.model_dump())  
    #converts api object to db object
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    return db_product   

#GetAllProducts
@app.get("/products")
def get_all_products(db: Session = Depends(get_db)):
    products = db.query(database_models.ProductModel).all()
    return products

#GetProductById
@app.get("/product/{product_id}")
def get_product_by_id(product_id: int, db: Session = Depends(get_db)):
    product = db.query(database_models.ProductModel)\
                .filter(database_models.ProductModel.id == product_id)\
                .first()

    if not product:
        return {"error": "Product not found"}

    return product

#EditFunction
@app.put("/product/{product_id}")
def update_product(
    product_id: int,
    updated_product: ProductSchema,
    db: Session = Depends(get_db)
):
    db_product = db.query(database_models.ProductModel)\
                   .filter(database_models.ProductModel.id == product_id)\
                   .first()

    if not db_product:
        return {"error": "Product not found"}

    db_product.name = updated_product.name
    db_product.description = updated_product.description
    db_product.price = updated_product.price
    db_product.quantity = updated_product.quantity

    db.commit()
    db.refresh(db_product)
    return db_product


#DeleteFunction
@app.delete("/product/{product_id}")
def delete_product(product_id: int, db: Session = Depends(get_db)):
    db_product = db.query(database_models.ProductModel)\
                   .filter(database_models.ProductModel.id == product_id)\
                   .first()

    if not db_product:
        return {"error": "Product not found"}

    db.delete(db_product)
    db.commit()
    return {"message": "Product deleted successfully"}

@app.post("/register")
def register(user: UserRegister, db: Session = Depends(get_db)):
    existing_user = db.query(database_models.User)\
        .filter(database_models.User.email == user.email)\
        .first()

    if existing_user:
        raise HTTPException(status_code=400, detail="Email already registered")

    new_user = database_models.User(
        email=user.email,
        password=hash_password(user.password)
    )

    db.add(new_user)
    db.commit()

    return {"message": "User registered successfully"}


@app.post("/login")
def login(user: UserLogin, db: Session = Depends(get_db)):
    db_user = db.query(database_models.User)\
        .filter(database_models.User.email == user.email)\
        .first()

    if not db_user:
        raise HTTPException(status_code=400, detail="Invalid credentials")

    if not verify_password(user.password, db_user.password):
        raise HTTPException(status_code=400, detail="Invalid credentials")

    return {
        "message": "Login successful",
        "user_id": db_user.id,
        "email": db_user.email
    }
