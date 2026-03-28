import numpy as np
a = np.array([[1, 2, 3], [4, 5, 6]])
print(a)
b = np.array([[7, 8, 9], [10, 11, 12]])
print(b)
# 垂直方向-列
print(np.concatenate((a, b), axis=0))
# 水平方向-行
print(np.concatenate((a, b), axis=1))