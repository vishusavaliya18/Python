import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from numpy import random


arr = np.array((4, 21, 50))
print(arr)
print(type(arr))


#=== 1d Array=====
print("======this is a 1d array example======")
arr1 = np.array([4,21,206,207])
print(arr1)


# =========2d array==========
print("==========this is a 2d array example=========")
arr2 = np.array([[4,5,6], [7,8,9]])
print(arr2)


# ==========3d array=============
print("======this is a 3d array example======")
arr3 = np.array([[[1,2,3,4], [5,6,7,8]]])
print(arr3)

arr4 = np.array([3, 4, 5, 6], ndmin=5)
print(arr4) 

print(arr.ndim)
print(arr1.ndim)
print(arr2.ndim)
print(arr3.ndim)
print(arr4.ndim)



# =========array indexing==============

print(arr[1])
print(arr1[2] + arr1[3])


print("=access 2d array=")
print(arr2[0,1])

print("=access 3d array=")
print(arr3[0,1,3])


# =======array slicing=============

print(arr[0:3])
print("negative slicing")
print(arr1[:-3])
print(arr[1:3:4])


print("======2d array slicing=====")
print(arr2[0:2, 2])


print("=======array copy========")
x = arr.copy()
print(x)


print("====array view====")
y= arr.view()
arr[2]= 401
print(y)

print(arr.shape)
print(arr2.reshape(-1))

for x in arr2:
    print(x)

for a in arr3:
    for b in a:
        for c in b:
            print(c)

arr5 = np.concatenate((arr1, arr))

print(arr5)

z = np.where(arr == 4)
print(z)

k = np.searchsorted(arr, [4,207])
print(k)

print(np.sort(arr1))


print("filter in array======")
arr9 = np.array([1,2,3,4,5,6,7,8,9,11,22,33,44,55,66,77,88])
filter_arr = []
for d in arr9:
    if d > 3:
        filter_arr.append(True)
    else:
        filter_arr.append(False)
newarr = arr9[filter_arr]
print(filter_arr)
print(newarr)

print("======random number========")
v = random.randint(20,size=(9))
n = random.rand()
print(n)
print(v)

k = random.choice([1, 2, 3, 4, 5, 6])
print(k)

sns.displot([11, 22, 33, 44, 55])
plt.show()
print("this is loc,scale+======")
g = random.normal(scale = 2,loc= 2,size= (2,4))
print(g)


print("==normal====")
sns.displot(random.normal(size=1000), kind= "kde")
plt.show()
print("==binomial=====")

sns.displot(random.binomial(n = 1, p = 0.5, size=1000))
plt.show()

data = {
    "normal": random.normal(loc = 50, scale = 5,size=1000),
    "binomial": random.binomial(n=100, p = 0.5, size = 1000)
}

sns.displot(data,kind="kde")
plt.show()


print("-----possition-----")
sns.displot( random.poisson(lam=2, size= 1000))
plt.show()


print("----visulization-------")
sns.displot(random.exponential(size = 1000),kind= "kde")
plt.show()


print("chisquare")
sns.displot(random.chisquare(df=1, size=1000), kind="kde")

plt.show()



sns.displot(random.pareto(a=2, size=1000))

plt.show()


# =======simple arithmetic=============
narr = np.add(arr, arr2)
narr1 = np.multiply(arr, arr2)
f =np.lcm(arr, arr2)
print(f)
print(narr)
print(narr1)

arr11 = np.array([1, 1, 1, 2, 3, 4, 5, 5, 6, 7])

x = np.unique(arr11)

print(x)

arr1 = np.array([1, 2, 3, 4])
arr2 = np.array([3, 4, 5, 6])

newarr = np.union1d(arr1, arr2)

print(newarr)

arr1 = np.array([1, 2, 3, 4])
arr2 = np.array([3, 4, 5, 6])

newarr = np.intersect1d(arr1, arr2, assume_unique=True)

print(newarr)
