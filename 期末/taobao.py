import requests
from bs4 import BeautifulSoup
import pandas as pd
import matplotlib.pyplot as plt
from bs4 import BeautifulSoup as bf

headers = {
    "User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/109.0.0.0 Safari/537.36 SLBrowser/9.0.3.5211 SLBChan/103"
    # 打开浏览器 网址：about:version 找用户代理
}
url = "https://s.taobao.com/search?page=1&q=%E8%8D%89%E8%8E%93"  # 搜索草莓
# content = requests.get(url, headers=headers).text

# response = requests.get(url, headers=headers)
# content = response.text
#
# # 写文件
# outfile = open("html/strawberry.html", "w", encoding="utf-8")
# outfile.write(content)
# outfile.close()

# 读文件
# path = "html/strawberry.html"
# html = open(path, "rb")  # 读方式rb
# bs = bf(html)
# print(bs)
with open('html/strawberry.html', 'rb') as file:
    # 读取文件内容
    content = file.read()
    soup = BeautifulSoup(content, 'html.parser')
    items = soup.find_all('div', class_='item')  # 找到所有商品信息所在的标签
    data = []

# 提取商品信息：
for item in items:
    title = item.find('div', class_='title').text.strip()  # 商品标题
    price = item.find('strong').text.strip()  # 商品价格
    sales = item.find('div', class_='deal-cnt').text.strip()  # 商品销量

    data.append({'标题': title, '价格': price, '销量': sales})
df = pd.DataFrame(data)  # 将数据转为DataFrame格式
print(df)

# # 将价格转为数字类型
# df['价格'] = df['价格'].str.replace('¥', '').astype(float)
#
# # 将销量转为数字类型
# df['销量'] = df['销量'].str.replace('人付款', '').astype(int)
#
# # 统计每个价格区间的商品数量
# bins = [0, 100, 200, 500, 1000, float('inf')]
# labels = ['0-100', '100-200', '200-500', '500-1000', '1000+']
# df['价格区间'] = pd.cut(df['价格'], bins=bins, labels=labels)
# price_counts = df['价格区间'].value_counts().sort_index()
#
# # 绘制价格区间和商品数量的柱状图
# plt.bar(price_counts.index, price_counts.values)
# plt.xlabel('价格区间')
# plt.ylabel('商品数量')
# plt.title('淘宝商品价格分布')
# plt.show()