import pandas as pd
data = pd.read_excel('data/客户信息.xlsx')
data.head()

import matplotlib.pyplot as plt
plt.scatter(data.iloc[:, 0], data.iloc[:, 1], c="green", marker='*')
plt.xlabel('age')
plt.ylabel('salary')
plt.show()

from sklearn.cluster import KMeans
kms = KMeans(n_clusters=3, random_state=123)
kms.fit(data)
label = kms.labels_
label = kms.fit_predict(data)
print(label)

plt.scatter(data[label == 0].iloc[:, 0], data[label == 0].iloc[:, 1], c="red", marker='o', label='class0')
plt.scatter(data[label == 1].iloc[:, 0], data[label == 1].iloc[:, 1], c="green", marker='*', label='class1')
plt.scatter(data[label == 2].iloc[:, 0], data[label == 2].iloc[:, 1], c="yellow", marker='+', label='class2')
plt.xlabel('age')
plt.ylabel('salary')
plt.legend()
plt.show()

# 补：查看各标签⼈的收⼊均值
print(data[label == 0].iloc[:, 1].mean())
print(data[label == 1].iloc[:, 1].mean())
print(data[label == 2].iloc[:, 1].mean())