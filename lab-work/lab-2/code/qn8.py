print("xxx AREA CALCULATOR xxx")
print("1. Area of Circle")
print("2. Area of Rectangle")
print("3. Area of Triangle")

match int(input("Enter your choice: ")):
    case 1:
        radius = float(input("Enter radius: "))
        print("Area of Circle =", 3.14159 * radius ** 2)

    case 2:
        length = float(input("Enter length: "))
        breadth = float(input("Enter breadth: "))
        print("Area of Rectangle =", length * breadth)

    case 3:
        base = float(input("Enter base: "))
        height = float(input("Enter height: "))
        print("Area of Triangle =", 0.5 * base * height)

    case _:
        print("Invalid choice")