import pandas as pd
# data1
data1_index = [1, 2, 3, 4]
data1_column = ["学号", "姓名", "课程代码"]
data1_data = [
    [1001, "test_name1", "2001"],
    [1002, "test_name2", "2001"],
    [1003, "test_name3", "2001"],
    [1004, "test_name4", "2001"]
]
data1 = pd.DataFrame(
    index=data1_index,
    columns=data1_column,
    data=data1_data
)
print(data1)
# data2
data2_index = [1, 2, 3, 4]
data2_column = ["学号", "课程名", "成绩", "课程代码"]
data2_data = [
    [1001, "数据挖掘", 99, "2001"],
    [1002, "web应用", 92, "2001"],
    [1003, "微信小程序", 95, "2002"],
    [1005, "高等数学", 90, "2002"]
]
data2 = pd.DataFrame(
    index=data2_index,
    columns=data2_column,
    data=data2_data
)
print(data2)

# 自然连接（内连接）
data3 = pd.merge(data1, data2, on=["学号", "课程代码"])
print(data3)
