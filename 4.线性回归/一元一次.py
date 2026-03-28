import pandas as pd
df = pd.read_excel("data/IT行业收入表.xlsx")
print(df.head())

x = df[["工龄"]]
y = df["薪水"]

# 绘制散点图
import matplotlib.pyplot as plt
plt.scatter(x, y)
# plt.show()

from sklearn.linear_model import LinearRegression
# 实例化
regr = LinearRegression()
regr.fit(x, y)
print(regr.coef_[0])
print(regr.intercept_)

plt.plot(x, regr.predict(x), color="pink")
plt.show()