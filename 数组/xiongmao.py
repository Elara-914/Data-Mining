'''
import pandas as pd
test_series = pd.Series(
    index=[1, 2, 3, 4, 5],
    data=["test1", "test2", "test3", "test4", "test5"]
)
print(test_series)
# 数据类型：object(对象)  转类型：int() str()
print(test_series[3])
# 索引下标自己设置了，从1开始
# print(str(test_series[3]))
str_list = []
for i in range(1, 6, 1):
    temp_str = str(test_series[i])
    str_list.append(temp_str)
#     append:用一个扔一个
print(str_list)
'''

import pandas as pd
stu_info = pd.DataFrame(
    index=[1001, 1002, 1003],
    # columns
    columns=["姓名", "专业"],
    data=[
        ["name1", "软件工程"],
        ["name2", "电信"],
        ["name3", "数字媒体"]
    ]
)
print(stu_info)
pd.read_excel("")