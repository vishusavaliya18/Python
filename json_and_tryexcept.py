import json

# some JSON:
x =  '{ "name":"John", "age":30, "city":"New York"}'

# convert in to python:
y = json.loads(x)

# the result is a Python dictionary:
print(y["age"])

# convert into json
y = json.dumps(x)
print(y)

print(json.dumps({"name": "John", "age": 30}))
print(json.dumps(["apple", "bananas"]))
print(json.dumps(("apple", "bananas")))
print(json.dumps("hello"))
print(json.dumps(42))
print(json.dumps(31.76))
print(json.dumps(True))
print(json.dumps(False))
print(json.dumps(None))



# ==============TRY EXCEPTION==============================

try:
    print(z)
except:
    print("Exception Accure")


try:
  print(i)
except NameError:
  print("Variable x is not defined")
except:
  print("Something else went wrong")



try:
  print("Hello")
except:
  print("Something went wrong")
else:
  print("Nothing went wrong")

try:
  print(x)
except:
  print("Something went wrong")
finally:
  print("The 'try except' is finished")


try:
  f = open("demofile.txt")
  try:
    f.write("Lorum Ipsum")
  except:
    print("Something went wrong when writing to the file")
  finally:
    f.close()
except:
  print("Something went wrong when opening the file")