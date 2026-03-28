# 构造数据
x = [[1, 0], [5, 1], [6, 4], [4, 2], [3, 2]]
y = [0, 1, 1, 0, 0]

# 模型训练
from sklearn.linear_model import LogisticRegression
model = LogisticRegression()    # 实例化
model.fit(x, y)

print(model.predict([[2, 2]]))
print(model.predict([[2, 2], [1, 1], [5, 5]]))