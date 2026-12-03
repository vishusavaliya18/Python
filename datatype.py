#----------------------------- list data type-----------------------------------------------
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
list = ["Ram" ,4 ,True ,"Lakshaman" ,5.3]
for x in list:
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
