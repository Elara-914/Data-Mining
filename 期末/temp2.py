import pandas as pd
import plotly.express as px

# 1. 数据加载与预处理
data = pd.read_csv('data/qiwen.csv')
print("数据列名:", data.columns)

# 处理缺失值
data.dropna(inplace=True)

# 确保'日期时间'列是datetime类型
data['Date Time'] = pd.to_datetime(data['Date Time'], format="%d.%m.%Y %H:%M:%S")

# 2. 数据探索
print("数据前几行预览:\n", data.head())
print("数据统计摘要:\n", data.describe())

# 3. 总体温度趋势分析
# 计算每年的全球平均温度
yearly_avg = data.set_index('Date Time').resample('Y')['T (degC)'].mean()

# 交互式绘图
fig = px.line(yearly_avg.reset_index(), x='Date Time', y='T (degC)',
title='全球年平均温度变化趋势', markers=True)
fig.update_layout(xaxis_title='日期', yaxis_title='平均温度 (°C)', hovermode='x unified')
fig.show()