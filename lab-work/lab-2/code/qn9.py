match int(input("Enter month number (1-12): ")):
    case 1 | 3 | 5 | 7 | 8 | 10 | 12:
        print("31 Days")

    case 4 | 6 | 9 | 11:
        print("30 Days")

    case 2:
        print("28 Days")

    case _:
        print("Invalid month number")