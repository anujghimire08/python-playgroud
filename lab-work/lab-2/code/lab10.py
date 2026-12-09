print("xxx Restaurant RESTAURANT MENU xxx")
print("1. Pizza  - Rs. 300")
print("2. Burger - Rs. 200")
print("3. Momo   - Rs. 150")
print("4. Chowmein - Rs. 180")
print("5. Exit")

match int(input("Enter your choice: ")):
    case 1:
        quantity = int(input("Enter quantity: "))
        price = 300
        total = price * quantity
        print("Item: Pizza")
        print("Price: Rs.", price)
        print("Quantity:", quantity)
        print("Total Bill: Rs.", total)

    case 2:
        quantity = int(input("Enter quantity: "))
        price = 200
        total = price * quantity
        print("Item: Burger")
        print("Price: Rs.", price)
        print("Quantity:", quantity)
        print("Total Bill: Rs.", total)

    case 3:
        quantity = int(input("Enter quantity: "))
        price = 150
        total = price * quantity
        print("Item: Momo")
        print("Price: Rs.", price)
        print("Quantity:", quantity)
        print("Total Bill: Rs.", total)

    case 4:
        quantity = int(input("Enter quantity: "))
        price = 180
        total = price * quantity
        print("Item: Chowmein")
        print("Price: Rs.", price)
        print("Quantity:", quantity)
        print("Total Bill: Rs.", total)

    case 5:
        print("Thank you for visiting!")

    case _:
        print("Invalid choice")