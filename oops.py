class Product: 
  def __init__(self,name,price): 
    self.name = name
    self.price = price

  def getInfo(self): 
    return f"{self.name}, {self.price}"

  def __str__(self):
    return self.name

bat = Product("abc",20)
print(bat.getInfo())
print(bat)