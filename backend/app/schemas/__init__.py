from pydantic import BaseModel, EmailStr
class ProductBase(BaseModel):
    title:str; description:str; price:float; supplier_price:float; margin:float; category:str; image:str; ai_score:int; stock:int; supplier_id:int
class ProductCreate(ProductBase): pass
class ProductRead(ProductBase):
    id:int
    class Config: from_attributes=True
class UserCreate(BaseModel): email:EmailStr; password:str; role:str='customer'
class Token(BaseModel): access_token:str; token_type:str='bearer'
class OrderItemCreate(BaseModel): product_id:int; quantity:int
class OrderCreate(BaseModel): items:list[OrderItemCreate]
class ReviewCreate(BaseModel): rating:int; comment:str
