from pathlib import Path
path = Path("filehandling")/"test.txt"
print(path)
# with open(path,"r") as file:
#  # print(file)
#  content = file.read()
#  print(content) -> real whole file at a time 

with open(path, "r") as file: 
  # print(file.readline()) -> read one line an time.
  # print(file.readlines()) -> read all line at once and kept inside list[] 
   for line in file:  #
    print(line.strip().upper())


