# 读取数据
import pandas as pd
df = pd.read_excel("data/股票客户流失.xlsx")
print(df)

x = df.drop(columns="是否流失")
y = df["是否流失"]
# print(x)
# print(y)

# 模型训练
from sklearn.model_selection import train_test_split
x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.2, random_state=1)
# 设置random_state使得每次划分的数据一样

from sklearn.linear_model import LogisticRegression
# 实例化
model = LogisticRegression()
model.fit(x_train, y_train)

# 模型使用：预测概率：左列是分类为0的概率，右列是分类为1的概率
# 预测方法1
y_pred = model.predict(x_test)
print(y_pred)  # 直接打印

# 预测方法2：创建DataFrame对象打印（另一种方式）
a = pd.DataFrame()
a["预测值"] = list(y_pred)
a["实际值"] = list(y_test)
print(a)

# 预测方法3
from sklearn.metrics import accuracy_score
score = accuracy_score(y_pred, y_test)  # 先放预测值，再放实际值
print(score)

# 预测方法4
y_pred_proba = model.predict_proba(x_test)
print(y_pred_proba)
# 预测方法5：另⼀种查看概率的⽅式
a = pd.DataFrame(y_pred_proba, columns=['不流失概率', '流失概率'])
print(a.head())
# 只查看流失的概率（也即y=1概率，即上⾯⼆维数组的第⼆列）
print(y_pred_proba[:, 1])
print(a['流失概率'])
# 查看各个特征变量的系数
print(model.coef_)
print(model.intercept_)