from pydantic import BaseModel

class UserCreate(BaseModel):
    email: str
    password: str


class ProductCreate(BaseModel):
    name: str
    price: float
    stock: int


class ProductOut(BaseModel):
    id: int
    name: str
    price: float
    stock: int

    class Config:
        from_attributes = True


class SaleCreate(BaseModel):
    product_id: int
    quantity: int


class SaleOut(BaseModel):
    id: int
    product_id: int
    quantity: int
    total_price: float

    class Config:
        from_attributes = True