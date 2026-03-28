import pandas as pd
df = pd.read_excel('data/客户信息及违约表现.xlsx')
# print(df.head())

# 提取特征变量和目标变量
x = df.drop(columns='是否违约')
y = df['是否违约']
# print(x.head())
# print(y.head())

# 划分训练集和测试集
from sklearn.model_selection import train_test_split
x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.2, random_state=1)

# 引入决策树-模拟训练
from sklearn.tree import DecisionTreeClassifier
model = DecisionTreeClassifier(max_depth=3)
model = model.fit(x_train, y_train)
print(model)

# graphviz
from sklearn.tree import export_graphviz
import graphviz
dot_data = export_graphviz(model, out_file=None, class_names=['0', '1'])
graph = graphviz.Source(dot_data)
graph.render('决策树可视化')

# 预测是否违法
y_pred = model.predict(x_test)
print(y_pred)

# 将预测值和实际值汇总看一下
a = pd.DataFrame()  # 创建一个空DataFrame
a['预测值'] = list(y_pred)
a['实际值'] = list(y_test)
print("预测值和实际值汇总：")
print(a)

# 查看模型预测准确度
from sklearn.metrics import accuracy_score
score = accuracy_score(y_pred, y_test)
print("模型预测准确度：")
print(score)

# 2.预测不违约&违约概率
y_pred_proba = model.predict_proba(x_test)
b = pd.DataFrame(y_pred_proba, columns=["不违约", "违约"])
print(b.head())

# 3.模型预测效果评估
# ROC曲线相关知识
from sklearn.metrics import roc_curve
fpr, tpr, thres = roc_curve(y_test.values, y_pred_proba[:, 1])

# 将阈值tpr、假警报率fpr、命中率tpr汇总看一下
a = pd.DataFrame()  # 创建一个空DataFrame
a['阈值'] = list(thres)
a['假警报率'] = list(fpr)
a['命中率'] = list(tpr)
print(a)

# 求出AUC值
from sklearn.metrics import roc_auc_score
score = roc_auc_score(y_test.values, y_pred_proba[:, 1])
print("AUC：")
print(score)

# 绘制ROC曲线，注意图片展示完要将其关闭才会执行下面的程序
import matplotlib.pyplot as plt
plt.plot(fpr, tpr)
plt.show()

# 特征重要性评估
print(model.feature_importances_)