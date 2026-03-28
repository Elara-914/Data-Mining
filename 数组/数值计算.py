import numpy as np

'''
#数值索引
test_list = [1, 2, 3, 4, 5]
test_array = np.array(test_list)
print(test_array[0])
#索引从0开始
print(test_array[1:3])
print(test_array[-3:])

'''

'''
# bool索引
test_array = np.random.rand(10)
print(test_array)
mask = test_array > 0.5
print(mask)
print(test_array[mask])
'''

'''
# 复制与赋值
test_array = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
])
# 赋值：2改会影响1
print(test_array)
test_array2 = test_array
print(test_array2)
test_array2[1][1] = 50
print(test_array2)
print(test_array)
# 复制：2改不影响1
test_array2 = test_array.copy()
print(test_array2)
test_array2[1][1] = 100
print(test_array2)
print(test_array)

'''

# 数值计算
import numpy as np
test_array = np.array([
    [1, 2, 3],
    [4, 5, 6]
])
print(test_array)
# 合计sum
# print(test_array.sum())
print(np.sum(test_array))
# axis=0 列  axis=1 行
# 列合计sum(表,axis=0)
print(np.sum(test_array, axis=0))
# 行合计sum(表,axis=1)
print(np.sum(test_array, axis=1))
# 累乘prod
print(test_array.prod())
# 按列累乘
print(test_array.prod(axis=0))
# 按行累乘
print(test_array.prod(axis=1))
# 最小值min
print(test_array.min())
# 按列取最小值
print(test_array.min(axis=0))
# 按行取最小值
print(test_array.min(axis=1))
# 最大值max
print(test_array.max())
# 平均值mean
print(test_array.mean())
# 按列取平均值
print(test_array.mean(axis=0))
# 按行取平均值
print(test_array.mean(axis=1))
# 标准差std
print(test_array.std())
# 方差var
print(test_array.var())
# <=2的全部为2，>=4的全部为4 clip 闭区间
print(test_array.clip(2, 4))
# 四舍五入
test_array = np.array([1.2, 3.6, 6.41])
print(test_array.round())
print(test_array.round(decimals=1))