import pandas as pd
import matplotlib.pyplot as plt

mydata = {
    'cars' : ["BMW", "Volvo", "Ford"],
    'passing' : [3, 7, 2]

}
myvar = pd.DataFrame(mydata)
print(myvar)

print("=======series=======")

a = [1,4,6,7,9]
print(pd.Series(a))
print(pd.Series(a[2]))

print(pd.Series(a, index= ['x', 'y', 'z', 'a', 'b']))


calery = {
    "day1" : 300,
    "day2": 400,
    "day3": 599
}
print(pd.Series(calery))

print("=======dataframe============")

datas = {
    "calerys" : [200, 400, 500, 600],
    "duration" : [2, 5, 7, 9]
}
print(pd.DataFrame(datas))

df= pd.DataFrame(datas, index = ["Day1", "Day2", "Day3", "Day4"])
print(df)
print("================CSV FILE read==================")

df = pd.read_csv("data.csv")
print(df)
print(df.to_string())

data = {
  "Duration":{
    "0":60,
    "1":60,
    "2":60,
    "3":45,
    "4":45,
    "5":60
  },
  "Pulse":{
    "0":110,
    "1":117,
    "2":103,
    "3":109,
    "4":117,
    "5":102
  },
  "Maxpulse":{
    "0":130,
    "1":145,
    "2":135,
    "3":175,
    "4":148,
    "5":127
  },
  "Calories":{
    "0":409,
    "1":479,
    "2":340,
    "3":282,
    "4":406,
    "5":300
  }
}

df = pd.DataFrame(data)

print(df) 



# ===========Pandas - Analyzing DataFrames==========

df = pd.read_csv('data.csv')
print(df.head(6))
print(df.tail())
print(df.info())



# ===========cleaning data==============
new_df = df.dropna( )
print(new_df.to_string())
df.fillna(100,inplace= True)
df.fillna({"Calories": 130}, inplace=True)


# df = pd.read_csv('data.csv')

# df['Date'] = pd.to_datetime(df['Date'], format='mixed')

# print(df.to_string())

# df.dropna(subset=['Date'], inplace = True)
# for x in df.index:
#   if df.loc[x, "Duration"] > 120:
#     df.loc[x, "Duration"] = 120
print(df.duplicated())


df = pd.read_csv('datas.csv')

df.plot()

plt.show()

