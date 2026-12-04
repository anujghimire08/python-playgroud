import jwt, time
from datetime import datetime,timedelta,timezone


# encoding jwt
samaya =  datetime.now(timezone.utc)  + timedelta(seconds=5)
print(samaya)
secret_key = "fsfdaedaljdfgfrgrlgfdgdfgfdgdsfsdfohweryu837y48jehjwhdjksahuy3uudhkf"
payload={
  "sub" : 101,
  "role": "ADMIN",
  "exp": samaya,
  "iat": datetime.now(timezone.utc)
}


encode_jwt = jwt.encode(payload, secret_key, algorithm="HS256")

print("jwt generated: ", encode_jwt)

# time.sleep(6)

# decoding jwt
try: 
  decode_jwt = jwt.decode(encode_jwt ,secret_key,algorithms=["HS256"], options={"require": ["iat","exp","sub"]})
  print("jwt decoded: " , decode_jwt)
  
except jwt.ExpiredSignatureError:
    print("Token expired!")

except jwt.MissingRequiredClaimError as error:
    print("Missing required claim:", error)

except jwt.InvalidTokenError:
    print("Invalid token!")