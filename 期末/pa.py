import requests
import re
from bs4 import BeautifulSoup as bf

headers = {
    "User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/109.0.0.0 Safari/537.36 SLBrowser/9.0.3.5211 SLBChan/103"
    # 打开浏览器 网址：about:version 找用户代理
}
# url = "https://new.qq.com/search?query=高考"
url = "https://news.qq.com/"
# content = requests.get(url, headers=headers).text
# # # print(content)
# #
# # 写文件-写进1个文件
# outfile = open("html/tengxun.html", "w", encoding="utf-8")
# outfile.write(content)
# outfile.close()

# 读文件
path = "html/gaokao.html"
html = open(path, "rb")  # 读方式rb
# bs = bf(html)
# print(bs)
bs = bf(html, 'html.parser')

def create_beautiful_soup(html, parser='html.parser'):
    return bf(html, parser)
# 使用函数并传递解析器
bs = create_beautiful_soup(html)

# 标题
pattern = "<a href=.*?<span class=\"title\">(.*?)</span>"
result = re.findall(pattern, str(bs), re.S)
print(result)