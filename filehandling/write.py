path = "test.txt";
# file = open(path, "w")

# file.write("anuj");
# file.close();


# better approach 

with open(path, "w") as file:
 file.write("hello xyzyu")

