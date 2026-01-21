from pydantic import BaseModel, EmailStr,Field
# PYDANTIC is a library which helps automatic data validation from frontend JSON data

class ProductSchema(BaseModel):
    name: str
    description: str
    price: float
    quantity: int

class UserRegister(BaseModel):
    email: str
    password: str = Field(..., max_length=72)

class UserLogin(BaseModel):
    email: EmailStr
    password: str    