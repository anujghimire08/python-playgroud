from pathlib import Path

path = Path("filehandling/products.txt")

products = ["Bat\n", "Ball\n", "Net\n"]

# Writing products
with open(path, "w", encoding="utf-8") as file:
    file.writelines(products)

# Reading products
with open(path, "r", encoding="utf-8") as file:
    for line in file:
        print(line.strip().upper())