import pandas as pd
# Series
series_index = [1001, 1002, 1003]
series_data = ["test1", "test2", "test3"]
test_series = pd.Series
print(test_series)
# DataFrame
df_index = [1, 2, 3]
df_column = ["学号", "姓名", "专业"]
df_data = [
    ["1001", "test1", "软工"],
    ["1002", "test2", "电信"],
    ["1003", "test3", "网工"],
]
test_df = pd.DataFrame(index=df_index, columns=df_column, data=df_data)
print(test_df)
# 读csv
csv_file = pd.read_csv("data/data.csv")
print(csv_file)
# 读excel
excel_file = pd.read_excel("data/excel_data.xlsx")
print(excel_file)
# 写excel
test_df.to_excel("data/df.xlsx")