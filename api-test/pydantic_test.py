from pydantic import BaseModel, ValidationError, Field

class Product(BaseModel): 
  name: str = Field(min_length=3, max_length= 50)
  description: str | None = None
  price: float = Field(gt=0)
  stock: int = Field(ge=0)

try:
 product = Product(
    price=4500,
    stock=10,
    name="Table Tennis Bat",
    description="dkfhdsf"
 )
#  gives products in order as defined in Product cause py follow model field order instead of argument order
 print(type(product))

#  converting product pydantic object to dicstionary
 product_dict = product.model_dump()
 print(product_dict)
 print(type(product_dict))


 #  converting product pydantic object to json
 product_json = product.model_dump_json()
 print(product_json)
 print(type(product_json))

 
except ValidationError as err: 
  print(err)