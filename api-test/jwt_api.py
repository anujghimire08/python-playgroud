from fastapi import FastAPI, HTTPException, Depends, Path, Body, Header, Cookie, Query
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from datetime import datetime, timezone , timedelta
from pydantic import BaseModel, Field, field_validator, EmailStr
from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError
import jwt

class Login(BaseModel):
  username: str = Field(min_length=1,max_length=30)
  password: str
  @field_validator("password")
  @classmethod
  def validate_password(cls, value):
     if len(value) < 6:
      raise ValueError("Password must contain at least 8 characters")
     return value

    
secret_key ="dhfdksjfdskhfjueyurhfdsfgudef"
def token_generator(user_id: int, role: str):
 payload= {"sub" : str(user_id), "role": role, "iat": datetime.now(timezone.utc), "exp": datetime.now(timezone.utc) + timedelta(minutes=15)}
 token = jwt.encode(payload, secret_key, algorithm="HS256")
 return token

   
app = FastAPI(
    telemetry={
        "tracing": False,
        "metrics": False,
        "logs": False
    }
)
security = HTTPBearer()
pw_hasher = PasswordHasher()

@app.get("/")
def home():
  print("end point end")
  return {"message": "SpinZone API is running!"}
# above is equal to home = app.get("/")(home) -> The actual home() execution happens later, when FastAPI receives a matching GET / request.  

@app.post("/login")
def loginHandler(credentials: Login):
  if(credentials.username == "anuj" and credentials.password == "1234567"):
     jwt_token = token_generator(101, "ADMIN")
     return {
       "access_token": jwt_token,
       "token_type": "bearer"
     }
  raise HTTPException(
      status_code=401,
      detail="Invalid Credentials"
  )

@app.get("/profile")
def get_profile(credentials: HTTPAuthorizationCredentials = Depends(security)):
 token = credentials.credentials
 try: 
  payload =  jwt.decode(token,secret_key,algorithms=["HS256"], options={
    "require": ["sub", "role", "iat", "exp"]
  })
  
  return  {
    "message": "Authenticated",
    "sub" : payload["sub"],
    "role" : payload["role"]
  }

 except jwt.exceptions.ExpiredSignatureError: 
   raise HTTPException(status_code=401, detail="token expired")
 except jwt.exceptions.InvalidTokenError: 
   raise HTTPException(status_code=401, detail="invalid token")

def admin_required(credentials: HTTPAuthorizationCredentials = Depends(security)):
  token = credentials.credentials
  try: 
   payload =  jwt.decode(token, secret_key, algorithms=["HS256"], options={"require": ["sub", "role", "iat", "exp"]})
   if(payload["role"] != "ADMIN"): 
     raise HTTPException(status_code=403, detail="admin access required")
   
   return payload
  except jwt.InvalidTokenError: 
    raise HTTPException(status_code=401,detail="invalid token")
  except jwt.ExpiredSignatureError:
    raise HTTPException(status_code=401, detail="token expired")

@app.get("/admin")
def admin_dashboard(response: dict = Depends(admin_required)):
  return {"message":"welcome to Admin Dashboard", "role": response["role"]}


@app.get("/products/{product_id}")
def get_product(product_id: int = Path(description="info about product ids")):
 if product_id <= 0:
   raise HTTPException(status_code=400, detail="Invalid product ID")
   
 return {"product_id": product_id}

@app.get("/check-client")
def get_client(x_client_version: str | None = Header(default="unknown")):
  return { "client_version": x_client_version }


# working with cookie
@app.get("/theme")
def get_theme(theme: str = Cookie(default="light")):
  return {"current theme": theme}


class ProductCreate(BaseModel):
   name : str = Field(min_length=3, max_length=50)
   price: float = Field(gt=0)
   stock: int = Field(ge=0)


@app.post("/products")
def create_product(product: ProductCreate):
  return {
    "message": "product created",
    "product": product.model_dump()
  }

class CustomerInfo(BaseModel):
  customer_id: int = Field(gt=0)
  name : str = Field(min_length=3, max_length=30)

class ProductInfo(BaseModel):
  product_id : int = Field(gt=0)
  qunatity: int = Field(ge=1,le=1000)

class OrderCreate(BaseModel): 
  customer: CustomerInfo
  product: ProductInfo

@app.post("/create-order", status_code=201)
def create_order(order: OrderCreate):
  return {
    "message": "order received",
    "data" : order.model_dump()
  }

@app.post("/mix/{id}")
def mix_params(limit: int = Query(ge=1, le=10),id : int = Path(ge=1), data : str = Body(min_length=1, max_length=20)):
  return {
    "query": limit ,
    "body": data ,
    "path": id ,
  }

class SIGNUP_REQUEST(BaseModel):
   username : str
   @field_validator("username", mode="after", check_fields=True)
   @classmethod
   def username_validate(cls,value):
     value = value.strip()
     if(len(value) < 3):
      raise ValueError("Username must contain at least 3 characters")
     return value

   email: EmailStr
   
   password: str = Field(min_length=8, max_length= 64)
   @field_validator("password", mode="after", check_fields=True)
   @classmethod
   def password_validator(cls,value):
     if not any(char.isupper() for char in value):
       raise ValueError("password must contain atleast one uppercase")
     if not any(char.islower() for char in value):
       raise ValueError("password must contain atleast one lowercase")
     if not any(char.isdigit() for char in value): 
       raise ValueError("Password must contain a number")
     return value



class  SIGNUP_RESPONSE(BaseModel): 
  username: str
  email: EmailStr

@app.post("/signup", response_model=SIGNUP_RESPONSE, status_code=201)
def signup_handler(request: SIGNUP_REQUEST):
  return {
    "username": request.username,
    "email": request.email,
    "password": pw_hasher.hash(request.password)
  }