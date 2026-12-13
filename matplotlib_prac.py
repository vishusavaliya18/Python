import matplotlib.pyplot as plt
import numpy as np



x = (1,2,3,4,5,6)
y = (10,20,30,40,50,60)

plt.plot(x,y, marker = '*', linestyle = 'dotted')

a = np.array([0,6])
b = np.array([0,200])
c = np.array([3,6,1,5])
plt.grid(axis = 'x')

plt.xlabel("Average Pulse")
plt.ylabel("Calorie Burnage")

plt.plot(a,b, 'o:r')
plt.plot(c, marker ='o',ms = 15,mec = 'b', mfc = 'c')
plt.show()

# ===========scatter=============
x = np.array([5,7,8,7,2,17,2,9,4,11,12,9,6])
y = np.array([99,86,87,88,111,86,103,87,94,78,77,85,86])
plt.scatter(x, y, color = 'hotpink')

x = np.array([2,2,8,1,15,8,12,9,7,3,11,4,7,14,12])
y = np.array([100,105,84,105,90,99,90,95,94,100,79,112,91,80,85])
plt.scatter(x, y, color = '#88c999')
plt.scatter(x,y)
plt.show()

# ========bar chart=========
x = np.array(["A", "B", "C", "D"])
y = np.array([3, 8, 1, 10])
plt.bar(x,y)
plt.show()
x = np.array(["A", "B", "C", "D"])
y = np.array([3, 8, 1, 10])

plt.barh(x, y,  color = "#4CAF50")

plt.show()

x = np.random.normal(170, 10, 250)

plt.hist(x)

plt.show()
y = np.array([35, 25, 25, 15])

plt.pie(y)
plt.show()

y = np.array([35, 25, 25, 15])
mylabels = ["Apples", "Bananas", "Cherries", "Dates"]

plt.pie(y, labels = mylabels)
plt.show() 