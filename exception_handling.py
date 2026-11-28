price = 44

try : 
  quantity = int(input("Enter quantity:"))
  total = price * quantity
except ValueError: 
  print("quantity cannot be string")
else: 
  print(total)
finally: 
 print("hello")



#  custom exception
 class InvalidAge(Exception):
   pass

def ageChecker(age):
   if(age < 18):
     raise InvalidAge("age must be above or 18")

   return "valid age"
   

try: 
  print(ageChecker(10))
except InvalidAge as err :
  print(err)  