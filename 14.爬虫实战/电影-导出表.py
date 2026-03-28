import re
import requests
import xlsxwriter as xw
from bs4 import BeautifulSoup as bf

# headers = {
#     "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/109.0.0.0 Safari/537.36 SLBrowser/9.0.3.1311 SLBChan/103"
# }
# base_url = "ttps://movie.douban.com/top250?start="
# result = ""
# for i in range(0,250,25):
#     url = base_url + str(i)
#     result = requests.get(url, headers=headers).text
#     file = open("html/html_" + str(int(i/25)+1) + ".html", 'w', encoding='utf-8')
#     file.write(str(result))
#     file.close()

title_data = []
score_data = []
for i in range(0, 250, 25):
    html = open('movie/html_' + str(int(i/25)+1) + '.html', 'rb')
    bs = bf(html, 'html.parser')

    # result = re.findall("<a class=.*?<span class=\"title\">(.*?)</span>", str(bs), re.S)
    result2 = re.findall("<span class=\"rating_num\" property=\"v:average\">(.*?)</span>", str(bs), re.S)
    for i in range(0, 25, 1):
        # title_data.append(result[i])
        score_data.append(result2[i])
# print(title_data)
# print(score_data)

# workbook = xw.Workbook("data/top_films_2.xlsx")  # 创建工作簿
# worksheet1 = workbook.add_worksheet("sheet1")  # 创建sheet
# worksheet1.activate()  # 激活表
# worksheet1.set_column(1, 1, 40)
# title = ['序号', '电影评分']  # 设置表头
# worksheet1.write_row('A1', title)  # 从A1单元格开始写入表头
# i = 2
# # for j in range(len(title_data)):
# #     insertData = [str(j+1), title_data[j]]
# #     row = 'A' + str(i)
# #     worksheet1.write_row(row, insertData)
# #     i += 1
# # workbook.close()   # 关闭表
# for j in range(len(score_data)):
#     insertData = [str(j+1), score_data[j]]
#     row = 'A' + str(i)
#     worksheet1.write_row(row, insertData)
#     i += 1
# workbook.close()   # 关闭表
#

# 统计分数
# # 定义评分分段的范围
# ranges = [(1, 25), (26, 50), (51, 75), (76, 100), (101, 125), (126, 150), (151, 175), (176, 200), (201, 225), (226, 250)]
# # 初始化每个分段的计数为0
# rating_counts = {f'{j[0]}-{j[1]}': 0 for j in ranges}
#
# # 遍历电影评分列表
# for i in score_data:
#     # 将字符串评分转换为浮点数
#     i = float(i_str)
#     # 找出评分所属的分段
#     for j in ranges:
#         if i >= j[0] and i < j[1]:
#             rating_counts[f'{j[0]}-{j[1]}'] += 1
#             break  # 找到后跳出内层循环
#
# # 打印每个分段的评分数量
# for range_str, count in rating_counts.items():
#     print(f'评分范围 {range_str}: {count} 部电影')
num_1 = 0
num_2 = 0
num_3 = 0
num_4 = 0
num = []
for i in range(0, len(score_data), 1):
    if(float(score_data[i]) >= 9.5):
        num_1 = num_1 + 1
    elif(float(score_data[i]) >= 9.0):
        num_2 = num_2 + 1
    elif (float(score_data[i]) >= 8.5):
        num_3 = num_3 + 1
    elif (float(score_data[i]) >= 8.0):
        num_4 = num_4 + 1
num.append(num_1)
num.append(num_2)
num.append(num_3)
num.append(num_4)
print(num)

from pyecharts import options as opts
from pyecharts.charts import Bar
from pyecharts.faker import Faker

c = (
    Bar()
    .add_xaxis(["9.5-10.0", "9.0-9.4", "8.5-8.9", "8.0-8.4"])
    .add_yaxis("评分分布", num)
    # .add_yaxis("电影名称", Faker.values())
    .set_global_opts(title_opts=opts.TitleOpts(title="豆瓣电影", subtitle="电影排名top250"))
    .render("bar_base_2.html")
)