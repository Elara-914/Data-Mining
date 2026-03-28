import pandas as pd
data = pd.read_excel('data/演示数据.xlsx')
data.head()

import matplotlib.pyplot as plt
plt.scatter(data.iloc[:, 0], data.iloc[:, 1], c="green", marker='*')
plt.xlabel('x')
plt.ylabel('y')
plt.show()

from sklearn.cluster import DBSCAN
dbs = DBSCAN()
dbs.fit(data)
label_dbs = dbs.labels_

print(label_dbs)

# 展示DBSCAN算法的聚类结果
plt.scatter(data[label_dbs == 0].iloc[:, 0], data[label_dbs == 0].iloc[:, 1], c="pink", marker='o', label='class0')
plt.scatter(data[label_dbs == 1].iloc[:, 0], data[label_dbs == 1].iloc[:, 1], c="blue", marker='*', label='class1')
plt.xlabel('x')
plt.ylabel('y')
plt.legend()
plt.show()

# KMeans VS DBSCAN
from sklearn.cluster import KMeans
kms = KMeans(n_clusters=2)
kms.fit(data)
label_kms = kms.labels_
print(label_kms)
plt.scatter(data[label_kms == 0].iloc[:, 0], data[label_kms == 0].iloc[:, 1], c="pink", marker='o', label='class0')
plt.scatter(data[label_kms == 1].iloc[:, 0], data[label_kms == 1].iloc[:, 1], c="blue", marker='*', label='class1')
plt.xlabel('x')
plt.ylabel('y')
plt.legend()
plt.show()