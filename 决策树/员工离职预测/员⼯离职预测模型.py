import pandas as pd
df = pd.read_excel('data/员工离职预测模型.xlsx')
# print(df.head())

df = df.replace({'⼯资': {'低': 0, '中': 1, '⾼': 2}})
print(df.head())

# 提取特征变量和⽬标变量
x = df.drop(columns='离职')
y = df['离职']
print(x.head())
print(y.head())

# 划分训练集和测试集
from sklearn.model_selection import train_test_split
x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.2, random_state=123)

# 模型训练
from sklearn.tree import DecisionTreeClassifier
model = DecisionTreeClassifier(max_depth=3, random_state=123)
model.fit(x_train, y_train)

# 直接预测是否离职
y_pred = model.predict(x_test)
print(y_pred[0: 100])
# 构造DataFrame对比
a = pd.DataFrame()
a['预测值'] = list(y_pred)
a['实际值'] = list(y_test)
print(a.head())

# 查看
from sklearn.metrics import accuracy_score
score = accuracy_score(y_pred, y_test)
print(score)

# 预测概率
y_pred_proba = model.predict_proba(x_test)
print(y_pred_proba[0: 5])
# 构造DataFrame对比
b = pd.DataFrame(y_pred_proba, columns=['不离职概率', '离职概率'])
# 默认第⼀列是分类为0的（或者数值较⼩的内容）内容，第⼆列是分类为1的内容
print(b.head())
# 查看y_pred_proba的第⼆列(离职概率)
# y_pred_proba[:,1]
# 逗号后⾯的数字1则表示第⼆列，如果把数字1改成数字0，则提取第⼀列不离职概率。

# 模型预测效果评估
from sklearn.metrics import roc_curve
fpr, tpr, thres = roc_curve(y_test, y_pred_proba[:,1])
a = pd.DataFrame()
a['阈值'] = list(thres)
a['假警报率'] = list(fpr)
a['命中率'] = list(tpr)
print(a)
# 删除第⼀⾏：
a = a[1:]
print(a)

# 绘制ROC曲线
import matplotlib.pyplot as plt
plt.plot(fpr, tpr)
plt.show()

# 求AUC值
from sklearn.metrics import roc_auc_score
score = roc_auc_score(y_test, y_pred_proba[:,1])
print(score)

# 可视化
from sklearn.tree import export_graphviz
import graphviz
dot_data = export_graphviz(model, out_file=None, class_names=['0', '1'])
graph = graphviz.Source(dot_data)
graph.render('决策树可视化')