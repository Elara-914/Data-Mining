import pandas as pd
import matplotlib.pyplot as plt

# 1. 数据加载
data = pd.read_csv('data/qiwen.csv')

print(data.columns)

# # 2. 数据探索
print(data.head())  # 查看数据的前几行
print(data.describe())  # 查看统计信息

# 4. 总体温度趋势分析
# 计算每年全球平均温度
yearly_avg = data.groupby('Date Time')['T (degC)'].mean()

# 绘制全球平均温度随时间变化的折线图
plt.figure(figsize=(12, 6))
plt.plot(yearly_avg.index, yearly_avg.values, marker='o')
plt.title('Global Average Temperature Over Time')
plt.xlabel('Date Time')
plt.ylabel('T (degC)')
plt.grid(True)
plt.show()
# #
# # 5. 区域性温度分析
# # 例如，分析特定纬度或经度范围内的温度
# # 这里只是示例，你可以根据需要设置具体的范围
# lat_range = (30, 60)  # 例如，分析北纬30到60度之间的温度
# long_range = (-120, 0)  # 例如，分析西经120到0度之间的温度
# regional_data = data[(data['latitude'] >= lat_range[0]) & (data['latitude'] <= lat_range[1]) &
#                      (data['longitude'] >= long_range[0]) & (data['longitude'] <= long_range[1])]
#
# # 计算该区域内每年的平均温度
# regional_yearly_avg = regional_data.groupby('Date Time')['T (degC)'].mean()
#
# # 绘制该区域温度随时间变化的折线图
# plt.figure(figsize=(12, 6))
# plt.plot(regional_yearly_avg.index, regional_yearly_avg.values, marker='*')
# plt.title('Regional Average Temperature Over Time')
# plt.xlabel('Date Time')
# plt.ylabel('T (degC)')
# plt.grid(True)
# plt.show()