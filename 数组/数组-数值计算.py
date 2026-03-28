import numpy as np
test_array = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
])
print(test_array)
# 合计sum
print(test_array.sum())
# axis=0 列  axis=1 行
# 列合计sum(表,axis=0)
print(np.sum(test_array, axis=0))
# 行合计sum(表,axis=1)
print(np.sum(test_array, axis=1))
# 最小值min
print(test_array.min(axis=1))
