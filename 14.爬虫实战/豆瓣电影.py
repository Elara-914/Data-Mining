import requests
import re
from bs4 import BeautifulSoup as bf

# url = "https://movie.douban.com/top250?start=0"
# 网页翻页--做一个循环
film_list = []
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/109.0.0.0 Safari/537.36 SLBrowser/9.0.3.1311 SLBChan/103"
}

# 读写完后注掉再进行操作

# for i in range(0, 250, 25):
#     url = "https://movie.douban.com/top250?start="+str(i)
#     # print(url)
#     content = requests.get(url, headers=headers).text
#
#     # 写文件(爬取次数太多会被发现）
#     path = "html/html_"+str(int(i/25)+1)+".html"
#     film_html = open(path, "w", encoding="utf-8")  #写方式w
#     film_html.write(content)
#     film_html.close()

for i in range(0, 250, 25):
    # 读文件
    path = "html/html_" + str(int(i / 25) + 1) + ".html"
    html = open(path, "rb")  # 读方式rb
    bs = bf(html)
    print(bs)

    pattern = "<a href=.*?<span class=\"title\">(.*?)</span>"
    result = re.findall(pattern, str(bs), re.S)
    print(result)

    # 每25次加入film_list中
#    for i in range(0, 25, 1):
#        film_list.append(result[i])
#     print(result)
# print(film_list)





# 随url变化而变化
# content = requests.get(url, headers=headers).text
# pattern = "<a href=.*?<span class=\"title\">(.*?)</span>"
# result = re.findall(pattern, content, re.S)
# print(result)