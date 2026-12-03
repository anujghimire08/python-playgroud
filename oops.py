from abc import ABC, abstractmethod
class Product: 
  store_name = "SpinZone"
  def __init__(self,name,price,dis=10): 
    self.name = name
    self._price = price
    self.__dis = dis

  @property 
  def price(self): 
    return self._price

  @property
  def getDis(self):
    return self.__dis
  
  @price.setter
  def setPrice(self, newPrice):
    if newPrice > 0:
        self._price = newPrice
    else:
        print("Price must be positive")




  def getInfo(self): 
    return f"{self.name}, {self._price}"

  def __str__(self):
    return self.name

bat = Product("abc",20)
print(bat.getInfo())
print(bat)
print(bat.store_name)
print(Product("sdd",2).store_name)


class TableTennisBat(Product): 
   def __init__(self, name, price,rubber_type):
    super().__init__(name, price)
    self.rubber_type = rubber_type

    def getInfo(self): 
     return f"{self.name}"

butterfly_bat = TableTennisBat("Tamca 500", 40000, "gyre")
print(butterfly_bat)
print(butterfly_bat.getDis)

# Class Method
class School : 
  name = "xyz"

  @classmethod
  def changeName(cls, newName):
   cls.name = newName

  def __str__(self):
    return f"{self.name} - is good"

  def __repr__(self):
   return f"School('{self.name}',Nepal)"



  @staticmethod
  def isNameAvailable(name):
    return bool(name)



print(School.name)
School.changeName("abc")
print(School.name)
print(School.isNameAvailable(School.name))
jkl = School()
print(jkl.isNameAvailable(School.name))

print(str(jkl))
print(repr(jkl))

# Dunder method	Purpose
# __init__()	Initialize object
# __str__()	Human-readable string
# __repr__()	Developer-friendly representation
# __len__()	Define len()
# __eq__()	Define ==


class Payment(ABC):
  @abstractmethod
  def pay(self,amt):
    pass

class Esewa(Payment):
    def pay(self, amount):
        print(f"Paid Rs. {amount} using eSewa")


class Khalti(Payment):
    def pay(self, amount):
        print(f"Paid Rs. {amount} using Khalti")

payment = Esewa()
payment.pay(1000)

payment2 = Khalti()
payment2.pay(2000)


products = ["Bat", "Ball", "Net"]

iterator = iter(products)
while True:
    try:
      product = next(iterator)
      print(product)
    except StopIteration:
      break

def get_products():
   yield "new Bat"
   yield "new Ball"
   yield "new Net" 
  #  yield pauses the function and remembers its state.

newProducts = get_products();


# DECORATOR 

def my_decorator(func):
  def wrapper():
    print("start")
    func()
    print("end")
  return wrapper

@my_decorator
def display_products():
  print("abc")
  print("def")
  print("ghi")


# list_products = my_decorator(display_products)
# list_products()
# instead of above two lines we can use py built-in @my_decorator and then 
display_products()


def decorator(func):
    def wrapper(*args, **kwargs):
        print("Args:", args)
        print("Kwargs:", kwargs)

        result = func(*args, **kwargs)
        return result

    return wrapper


@decorator
def add(a, b):
    return a + b


print(add(10, 20))