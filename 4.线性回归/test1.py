# 构造散点图
import matplotlib.pyplot as plt
x = [[1], [2], [4], [5]] # 嵌套列表
y = [2, 4, 6, 8]
plt.scatter(x, y)
# plt.show()

# 线性回归方程
# y = ax+b
from sklearn.linear_model import LinearRegression
regr = LinearRegression()
regr.fit(x, y)

regr.predict([[1.5]])
print(y)

# a的值
print(regr.coef_[0])
# b的值
print(regr.intercept_)