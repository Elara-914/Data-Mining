import pandas as pd
import math

df = pd.read_excel("data/IT行业收入表.xlsx")
print(df)

# print(df["工龄"])
x = df[["工龄"]]
# print(df["薪水"])
y = df[["薪水"]]


import matplotlib.pyplot as plt

# 散点图
plt.rcParams["font.sans-serif"] = ["SimHei"]
plt.scatter(x, y)
# 美观
plt.xlabel("工龄")
plt.ylabel("薪水")
# plt.show()


# 模型搭建
from sklearn.linear_model import LinearRegression
# 定义类regr
regr = LinearRegression()
regr.fit(x, y)

# 预测值(x)
predict_value = regr.predict(x)
#print(predict_value)


# 可视化
plt.plot(x, predict_value, color="pink")
# plt.show()

# 线性方程 一元一次：y = ax+b 求参数
print(regr.coef_[0])
print(regr.intercept_)
# 1：保留一位小数
print(round(regr.coef_[0][0], 1))
print(round(regr.intercept_[0], 1))
