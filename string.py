# Slicing with skip value
name = "vishakha"
print(name[:4])
print(name[1:5])

# Uppercase
print(name.upper())

# lowercase
print(name.lower())

# replace
print(name.replace("v","k"))

# concate
a = "hello"
b = "world!"
c = a+b
print(c)
c = a + " " + b
print(c)

# formate string
age = 20
print(f"Hi! my name is vishakha and my age={age}")

print(f"the price is {20*20} dollars")

# Escape Character
print("my name is \"Vishakha\" and i am 20 years old")

# count()
txt = "I love apples, apple are my favorite fruit"

x = txt.count("apple")

print(x)

# endwith(),len(),find()
str = "welcome"
print(str.endswith("come"))
print(len(str))
print(str.find("co"))
