import pandas as pd
# data1
data1_index = [1, 2, 3, 4]
data1_column = ["学号", "姓名"]
data1_data = [
    [1001, "test_name1"],
    [1002, "test_name2"],
    [1003, "test_name3"],
    [1004, "test_name4"]
]
data1 = pd.DataFrame(
    index=data1_index,
    columns=data1_column,
    data=data1_data
)
print(data1)
# data2
data2_index = [1, 2, 3, 4]
data2_column = ["学号", "课程名", "成绩"]
data2_data = [
    [1001, "数据挖掘", 99],
    [1002, "web应用", 92],
    [1003, "微信小程序", 95],
    [1005, "高等数学", 90]
]
data2 = pd.DataFrame(
    index=data2_index,
    columns=data2_column,
    data=data2_data
)
print(data2)

# 左连接（内连接）
data3 = pd.merge(data1, data2, how="left")
print(data3)
# 左连接（内连接）
data3 = pd.merge(data1, data2, how="right")
print(data3)

# 排序
data3.sort_values(by=["成绩"], ascending=[False], inplace=True)
# by排序 ascending升降序
print("排序后：")
print(data3)

# 过滤 iloc（intager location）筛选列/loc
data3.sort_values(by=["学号"], ascending=[True], inplace=True)
# by排序 ascending升降序
print("排序后：")
print(data3)
print(data3.iloc[1: 3, :])# 1:3取索引1跟2，大于等于1小于3
print(data3.loc["1002": "1004", :])