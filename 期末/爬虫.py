import requests
import re
from bs4 import BeautifulSoup as bf

# keywords = ["计算机", "人工智能", "软件"]
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/109.0.0.0 Safari/537.36 SLBrowser/9.0.3.1311 SLBChan/103"
}
url = "https://new.qq.com/search?query=高考"

def tengxunxinwen(url, headers):
    print(123)
    # result = requests.get(url, headers=headers).text
    # print(result)
    tengxunxinwen(url, headers)

    # # 写文件(爬取次数太多会被发现）
    # output = open("html/html_01.txt", "w", encoding="utf-8")  # 写方式:w
    # output.write(result)
    # output.close()
#
# for i in range(0, len(keywords), 1):
#     # 函数调用-传参数
#     # baiduxinwen(url, headers, i)  #url是写死的，只有一个值，要使url可变化
#     keyword = keywords[i]
#     # 拼接2
#     url = "https://www.baidu.com/s?rtt=1&bsst=1&cl=2&tn=news&ie=utf-8&word="+keyword

# # 读文件
    # path = "html/html_01"
    # html = open(path, "rb")  # 读方式rb
    # bs = bf(html)
    # # print(bs)

    # # pattern = "<a href=.*?<span class=\"title\">(.*?)</span>"
    # pattern = ""
    # result = re.findall(pattern, str(bs), re.S)
    # print(result)
