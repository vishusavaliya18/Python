# =====================modeule======================
import my_module

my_module.greeting("Jonathan")

a = my_module.person1["age"]
print(a)


# =======================Dates==========================
import datetime

x = datetime.datetime.now()
x = datetime.datetime.now()
x = datetime.datetime.now()
x = datetime.datetime.now()
x = datetime.datetime.now()

print(x.strftime("%S"))

print(x.strftime("%w"))

print(x.strftime("%A"))

print(x.strftime("%a"))
print(x)

y= datetime.datetime.now()

print(y.year)
print(y.strftime("%A"))

z = datetime.datetime(2020, 5, 17)

print(z)

a = datetime.datetime(2018, 6, 1)

print(a.strftime("%B"))