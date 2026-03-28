import numpy as np
data = np.array([[3, 2], [4, 1], [3, 6], [4, 7], [3, 9], [6, 8], [6, 6], [7, 7]])
print(data)

import matplotlib.pyplot as plt
plt.scatter(data[:, 0], data[:, 1], c="pink", marker='o', label='samples')
plt.legend()
plt.show()

# KMeans聚类 聚类成2类
from sklearn.cluster import KMeans
kms = KMeans(n_clusters=2)
kms.fit(data)

# 获取结果
label = kms.labels_
print(label)

plt.scatter(data[label == 0][:, 0], data[label == 0][:, 1], c="pink", maker='o', label='class0')
plt.scatter(data[label == 1][:, 0], data[label == 1][:, 1], c="blue", maker='*', label='class1')
plt.legend()
plt.show()

# 聚类成3类，并可视化呈现
kms_3 = KMeans(n_clusters=3)
kms_3.fit(data)
label_3 = kms_3.labels_
print(label_3)