# ----------------------------- list data type-----------------------------------------------
lst = ["Ram", 7, 2.5, True]
print(lst)

# length check
print(len(lst))

# access item
print(lst[0:3])

# change item
lst[2] = "sita"
print(lst)

# type check
print(type(lst))

# insert value
lst.insert(2,"Mango")
print(lst)

# append item
lst.append(4121)
print(lst)

# Extend item
lst1 = ["Riya" , 4 , True ,5]
lst2 = ["vishakha" , 21 , False ,4]
lst1.extend(lst2)
print(lst1)

lst1.remove(4)
print(lst1)
lst.pop()
lst1.pop(4)
print(lst1)

# Loop in list data type
list3 = ["Ram", 4, True, "Lakshaman", 5.3]
for x in list3:
    print(x)

for i in range(len(lst1)):
    print(i)

i=0
while i <len(lst1):
    print(i)
    i=i+1

#  list comprehension
fruit = ["Mango","Banana","Chickoo","Watermelon","Guavava"]
new = [x for x in fruit if 'a' in x]
print(new)

# sort list
fruit.sort()
print(fruit)
fruit.sort(reverse=True)
print(fruit)
fruit.sort(key = str.lower)
print(fruit)

# copy list
mylist = lst.copy()
print(mylist)

# join list
mydata = lst + lst1
print(mydata)

for x in lst:
    lst1.append(lst)
print(lst1)

lst.extend(lst1)
print(lst)

# ----------------------------------Tuple Datatype-----------------------------------
tpl = ("apple","banana","chickoo","mango")
print(tpl)
print(type(tpl))
print(len(tpl))
print(tpl[3])
print(tpl[-3])
print(tpl[2:4])
print(tpl[:3])

# update tuple
x = ("apple", "banana", "chickoo")
y = list(x)
y[1] = "Dragunfruit"
x = tuple(y)
print(x)

y.append("Guavava")
print(y)

color = ("pint", "Yellow", "Red")
(Dragunfruit, mango, apple) = color
print(Dragunfruit)
print(mango)
print(apple)

# loop in tuple
for i in range(len(color)):
    print(i)

# Join tuple
mytuple1 = tpl + color
multi = tpl * 2
print(mytuple1)
print(multi)
print(color.count("mango"))

# ---------------------------------------SET datatype--------------------------------------
set = {"apple", "mango", "Guavava", 1, 2.4}
print(len(set))
print(type(set))
print(set)

for x in set:
    print(x)

print("apple" not in set)

# add item
set.add("Orange")
print(set)

# update
set1 = {"red", "Yellow", "black", "White", "pink"}
set.update(set1)
print(set)

# Add Any Iterable
my_list = ["kiwi", "Pineapple"]
set.update(my_list)
print(set)

# remove set item
set.discard("Orange")
print(set)

print(set.pop())

# join set
print(set.union(set1))

print(set | set1)

# ---------------------------------Dictionary datatype-------------------------------------------
dict = {
     "Name" : "Vishakha",
     "Age" : 20,
     "City" : "Junagadh"
}
print(dict)
print(dict["Age"])
print(len(dict))
print(type(dict))
print(dict.get("Name"))
print(dict.keys())

# Add value
dict["State"] = "Gujarat"
print(dict.keys())

# change item
dict["Age"] = 21
print(dict)
dict.update({"Name" : "Krisha"})
print(dict)

# remove item
dict.pop("State")
# dict.popitem()
print(dict)

for i in dict:
    print(i)

for x in dict.values():
    print(x)

for v in dict.keys():
    print(v)

# Copy dictionary

dict1 = dict.copy()
print(dict1)

# nested dictionary
child1 = {"Name" : "Vaishali",
          "Age" : 23
          }

child2 = {
    "Name" : "Komal",
    "Age" : 27
}

my_family = {
    "child1" : child1,
    "child2" : child2
}
print(my_family)
print(my_family["child2"]["Name"])