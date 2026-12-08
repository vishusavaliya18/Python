# -------------------write file------------------
with open("demo.txt", "w") as f:
    f.write("hello! python ")

with open("demo.txt") as f:
    print(f.read())


# -------------Append file--------------

with open("demo.txt", "a") as f:
    f.write("My name is vishakha")
with open("demo.txt") as f:
    print(f.read())


# ------empty file create-------
# f = open("myfile.txt","x")

# --------------------read file-----------------
f= open("demo.txt")
print(f.read(5))
print(f.read())

with open("demo.txt") as f:
  print(f.readline())



# -------Remove file---------
import os
if os.path.exists("demofile.txt"):
  os.remove("demofile.txt")
else:
  print("The file does not exist")