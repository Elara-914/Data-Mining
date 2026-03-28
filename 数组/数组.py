import numpy as np
test_list = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
test_array = np.array(test_list)
print(test_array[1, 1])
print(test_array[1, 0:])
print(test_array[:, 2])
print(test_array[0:2, 1:3])
# 行跟列用，分隔开  列跟列用：分隔