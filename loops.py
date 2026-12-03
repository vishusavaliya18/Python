# ----------------------------for loop------------------------
print("------------this is simple for loop example")

fruit = ['banana', 'guavava', 'apple', 'mango']
for i in fruit:
    print(i)
# ---loop break
print("----------------this is break loop example---------------")

for x in fruit:
    print(x)
    if x == 'banana':
        break
# ---continue loop
print("----------------this is continue loop example---------")
for x in fruit:
    print(x)
    if x in 'guavava':
        continue
    print(x)

# ---range
for i in range(2,40,5):
    print(i)

lst = ['red', 'pink', 'white', 'black']
for x in fruit:
    for y in lst:
        print(x,y)

# ================================while loop=============================
i = 1
while i<6:
    print(i)
    i +=1
# ====loop break====
print("-------------break loop------")
i = 2
while i <=25:
    print(i)
    if i == 5:
        break
    i += 1

print("-------------continue loop------")
i = 2
while i <=25:
    i += 1
    if i == 5:
        continue
    print(i)

   