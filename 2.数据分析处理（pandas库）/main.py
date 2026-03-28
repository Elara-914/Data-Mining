import pandas as pd
import numpy as np

'''
# 自然连接
data1_index = [1, 2, 3]
data1_column = ["学号", "姓名"]
data1_data = [
    ["1001", "test1"],
    ["1002", "test2"],
    ["1003", "test3"],
]
data1 = pd.DataFrame(index=data1_data, columns=data1_column, data=data1_data)
print(data1)

data2_index = [1, 2, 3]
data2_column = ["学号", "成绩"]
data2_data = [
    ["1001", 92],
    ["1002", 95],
    ["1003", 88],
]
data2 = pd.DataFrame(index=data2_data, columns=data2_column, data=data2_data)
print(data2)
data = pd.merge(data1, data2)
print(data)
# 排序
data.sort_values(ascending=True)
print(data.sort_values(by="成绩", ascending=True))
'''

# 读excel
data1 = pd.read_excel("data/1.xlsx")
data2 = pd.read_excel("data/2.xlsx")
# 合并DataFrame
print(data1.iloc[0:9, 0:3])
print(data2.iloc[0:10, 0:3])
'''
data = pd.concat([data1, data2])
data.to_excel('final_output.xlsx', index=False)
print(data)
'''
# merge合并DataFrame，根据共同的列进行合并
merged_data = pd.merge(data1, data2, on="学号")
# print(merged_data)
merged_data.sort_values(by="成绩", ascending=False, inplace=True)
# 删除列
del merged_data["班级"]
print("排序后：")
print(merged_data)
merged_data.to_excel("data/3.xlsx")
'''
# 或者使用concat在列方向上合并
concatenated_data = pd.concat([data1, data2], axis=1)
print(concatenated_data)
# merge是根据一个或多个键(on=" ")将行连接起来，而concat是在指定轴(sxis= )上按顺序合并对象。
'''
