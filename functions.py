# --------simple function------------
def msg():
    print("hello! this is a python code")
msg()

print("=====calculate fun======")
def cal(a):
    return(a-30) * 5/9
print(cal(49))
print(cal(4))

# --------argument function--------------
def my_function(name):
    print("Hello", name)
my_function("Vishakha")

# --------------------This function expects 2 arguments, and gets 2 arguments::----------

def my_func(fname,lname):
    print(fname + ' ' + lname)
my_func("Welcome", "India")

def my_function1(animal, name):
  print("I have a", animal)
  print("My", animal + "'s name is", name)

my_function1(animal = "dog", name = "Buddy")

print("============sum of value========")
def sum(x,y):
    return x + y
result =sum (5 , 7)
print(result)

print("==============function in list=============")
def lst():
    return ["red", "pink", "black", "white"]
color = lst()
print(color[0])
print(color[1])
print(color[2])
print(color[3])

# ===============================Python *args and **kwargs============================

def my_functions(*kids):
    print("the youngest child is:" + kids[2])

my_functions("Email", "Tobias", "Linus")

def my_function(*args):
  print("Type:", type(args))
  print("First argument:", args[0])
  print("Second argument:", args[1])
  print("All arguments:", args)

my_function("Emil", "Tobias", "Linus")


def my_function(greeting, *names):
  for name in names:
    print(greeting, name)

my_function("Hello", "Emil", "Tobias", "Linus")

def my_function(*numbers):
  total = 0
  for num in numbers:
    total += num
  return total

print(my_function(1, 2, 3))
print(my_function(10, 20, 30, 40))
print(my_function(5))


def my_function(*numbers):
  if len(numbers) == 0:
    return None
  max_num = numbers[0]
  for num in numbers:
    if num > max_num:
      max_num = num
  return max_num

print(my_function(3, 7, 2, 9, 1))

def my_function(title, *args, **kwargs):
  print("Title:", title)
  print("Positional arguments:", args)
  print("Keyword arguments:", kwargs)

my_function("User Info", "Emil", "Tobias", age = 25, city = "Oslo")

# ===========function scop===================
def myfunc():
  x = 300
  print(x)

myfunc()

def myfunc():
  x = 300
  def myinnerfunc():
    print(x)
  myinnerfunc()

myfunc()


x = 300

def myfunc():
  print(x)

myfunc()

print(x)

# global scope
x = 300

def myfunc():
  x = 200
  print(x)

myfunc()

print(x)


# globale keyward
def myfunc():
  global x
  x = 300

myfunc()

print(x)


# The LEGB Rule

x = "global"

def outer():
  x = "enclosing"
  def inner():
    x = "local"
    print("Inner:", x)
  inner()
  print("Outer:", x)

outer()
print("Global:", x)

# ===========lambda function===========================

x = lambda a:a + 10
print(x(5))

x = lambda a, b : a * b
print(x(5, 6))

x = lambda a, b, c : a + b + c
print(x(5, 6, 2))

def myfunc(n):
  return lambda a : a * n

mydoubler = myfunc(2)

print(mydoubler(11))

# Using Lambda with filter()

numbers = [1, 2, 3, 4, 5, 6, 7, 8]
odd_numbers = list(filter(lambda x: x % 2 != 0, numbers))
print(odd_numbers)