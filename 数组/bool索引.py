import numpy as np

'''
# arange方法:
test_array = np.arange(0, 100, 10)
print(test_array)
mask = np.array([0, 0, 0, 1, 0, 0, 1, 1, 1, 1], dtype=bool)
print(mask)
print(test_array[mask])
'''

'''
# random.rand()方法
test_array = np.random.rand(10)
print(test_array)
mask = test_array > 0.5
# =优先级最低，跟其他符号在一起，最后算=
print(mask)
print(test_array[mask])
# 如果true(数组>0.5)，就打印出来

'''

'''
# where方法
test_array = np.array([1, 2, 3, 4, 5])
print(np.where(test_array >= 3))
# 过滤
print(test_array[np.where(test_array >= 3)])
'''


'''
# 对比两数组（输出布尔值）  前提：两数组一样长
test_array = np.array([1, 2, 3, 4])
test_array2 = np.array([1, 2, 3, 5])
print(test_array == test_array2)

'''

'''
# 逻辑与 逻辑或
test_array = np.array([1, 1, 0, 0])
test_array2 = np.array([1, 0, 0, 0])
print(test_array and test_array2)
print(test_array or test_array2)
'''

'''
#类型转换（低转高：强制转换）
test_arr = np.array([1, 2, 3], dtype=float)
test_arr2 = np.array([1, 2, 3.0])
print(test_arr)
print(test_arr2)
print(test_arr.dtype)
print(test_arr2.dtype)
'''

# 赋值与复制
test_array = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
])
print(test_array)
# test_array2 = test_array
# print(test_array2)
# test_array2[2][2] = 10
# print(test_array2)
# print(test_array)
# # 赋值：2改会影响1
test_array2 = test_array.copy()
print(test_array2)
test_array2[2][2] = 100
print(test_array2)
print(test_array)
# 复制：2改不影响1
