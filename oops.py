class Product: 
  store_name = "SpinZone"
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
print(bat.store_name)
print(Product("sdd",2).store_name)


class TableTennisBat(Product): 
   def __init__(self, name, price,rubber_type):
    super().__init__(name, price)
    self.rubber_type = rubber_type

    def getInfo(self): 
     return f"{self.name}"

butterfly_bat = TableTennisBat("Tamca 500", 40000)
print(butterfly_bat)