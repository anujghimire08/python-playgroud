from pydantic import BaseModel, Field


class ProductCreate(BaseModel):
    name: str = Field(min_length=3, max_length=50)
    price: float = Field(gt=0)
    category : str


class ProductResponse(BaseModel):
    id: int
    name: str
    price: float
    category : str

    