products: dict[str, int | str]= {"name": "Bat", "price": 4700}


def create_userinfo(name:str, age: int, gmail: str, isStudent: bool, hobby: str | None = None) -> dict : 
  return {
    "name": name, "age": age, "gmail" : gmail, "isStudent": isStudent
  }

print(create_userinfo("anuuj", 1000,"anuj@gmail.com", True))
print(type (create_userinfo("anuuj", 1000,"anuj@gmail.com", True)))

