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