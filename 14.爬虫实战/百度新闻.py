import requests
import re
headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/109.0.0.0 Safari/537.36 SLBrowser/9.0.3.1311 SLBChan/103"}
url = "https://www.baidu.com/s?ie=utf-8&medium=0&rtt=1&bsst=1&rsv_dl=news_t_sk&cl=2&wd=数据挖掘&tn=news&rsv_bp=1&oq=&rsv_sug3=9&rsv_sug1=5&rsv_sug7=100&rsv_sug2=0&rsv_btype=t&f=8&inputT=1880&rsv_sug4=1880"
content = requests.get(url, headers=headers).text
# 爬取信息 request获取
# print(content)

# 提取标题
pattern = "aria-label=\"标题：(.*?) data-click=\"{"
result_title = re.findall(pattern, content, re.S)
print(result_title)
print(len(result_title))
#
# 提取来源
pattern = "<span class=\"c-color-gray\" aria-label=\"新闻来源：(.*?)\">.*?</span>"
result_source = re.findall(pattern, content, re.S)
print(result_source)
print(len(result_source))

# 提取日期
pattern = "<span.*?aria-label=\"发布于：(.*?)\">.*?</span>"
result_time = re.findall(pattern, content, re.S)
print(result_time)
print(len(result_time))

# 提取网址
# target="_blank"：新网页跳转(web)
pattern = "<h3.*?<a href=\"(.*?)\" target=\"_blank\".*?"
result_address = re.findall(pattern, content, re.S)
print(result_address)
print(len(result_address))

# Ctrl+h:替换