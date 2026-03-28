import pandas as pd
import matplotlib.pyplot as plt

# 1. 数据加载
data = pd.read_csv('data/qiwen.csv')

# 2. 数据清洗（如果需要的话）
# 在这个例子中，我们假设数据已经是干净的，不需要额外的清洗

# 3. 数据探索
# 查看数据的前几行
print(data.head())

# 查看数据的统计信息
print(data.describe())

# 4. 数据可视化
# 绘制不同地点的销售数量对比图
plt.figure(figsize=(10, 6))
data.groupby('store_location')['sales_quantity'].sum().plot(kind='bar')
plt.title('Total Sales Quantity by Store Location')
plt.xlabel('Store Location')
plt.ylabel('Total Sales Quantity')
plt.show()

# 绘制不同天气的平均售价图
plt.figure(figsize=(10, 6))
data.groupby('weather')['price_per_kg'].mean().plot(kind='bar')
plt.title('Average Price per kg by Weather')
plt.xlabel('Weather')
plt.ylabel('Average Price per kg')
plt.show()

# 5. 相关性分析（如果需要的话）
# 例如，查看销售数量和价格之间是否存在相关性
correlation_matrix = data[['sales_quantity', 'price_per_kg']].corr()
print(correlation_matrix)