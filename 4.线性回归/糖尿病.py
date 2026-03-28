import pandas as pd
df = pd.read_csv("data/tangniaobing.csv")
print(df.head())

# x = df[["AGE", "SEX", "BMI", "BP", "S1", "S2", "S3", "S4", "S5", "S6"]]
x = df[["S6"]]
y = df["Y"]

from sklearn.linear_model import LinearRegression
rege = LinearRegression()
rege.fit(x, y)

import statsmodels.api as sm
x2 = sm.add_constant(x)
est = sm.OLS(y, x2).fit()
print(est.summary())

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

plt.plot(x, regr.predict(x), color="red")
plt.show()