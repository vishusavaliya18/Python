# if stetmant
a = 30
b = 300
if a < b:
    print("b is greater than a")

# ----------------------------------

num  = 15
if num > 0:
    print("Number is ppositive")

# -----------------------------------

is_login = True
if is_login:
    print("Welcome")


# Elif stetment
a1 = 33
b2= 22
if a1 > b2:
    print("A1 is greater than b")
else:
    print("B2 is greater than a")

# ------------------------------------------

mark = 90
if mark > 80:
    print("A gread")
elif mark > 65:
    print("B gread")
elif mark > 45:
    print("C gread")
else:
    print("You are fail")
# -----------------------------------

x = 90
y = 80
z = 50
if x>y and y>50:
    print("True")
# ----------------------------------

j = 40
if j>10:
    print("above 10")
    if j>20:
        print("above 20")
    else:
        print("it also above 20")

    # ------------------------
    age = 25
has_license = True

if age >= 18:
  if has_license:
    print("You can drive")
  else:
    print("You need a license")
else:
  print("You are too young to drive")


# -------------------------------------
score = 85
attendance = 90
submitted = True

if score >= 60:
  if attendance >= 80:
    if submitted:
      print("Pass with good standing")
    else:
      print("Pass but missing assignment")
  else:
    print("Pass but low attendance")
else:
  print("Fail")

# Case match condition
day = 4
match day:
  case 1:
    print("Monday")
  case 2:
    print("Tuesday")
  case 3:
    print("Wednesday")
  case 4:
    print("Thursday")
  case 5:
    print("Friday")
  case 6:
    print("Saturday")
  case 7:
    print("Sunday")


day = 4
match day:
  case 1 | 2 | 3 | 4 | 5:
    print("Today is a weekday")
  case 6 | 7:
    print("I love weekends!")