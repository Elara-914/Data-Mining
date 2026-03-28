import requests
# 定义函数并传参
def baiduxinwen(keyword, headers, index):
    # index:爬取网页个数序号（0开始）
    url = "https://www.baidu.com/s?rtt=1&bsst=1&cl=2&tn=news&ie=utf-8&word=" + keyword
    # print(url)
    result = requests.get(url, headers=headers).text
    # print(result)
    path = "output/test" + str(index+1) + ".txt"  #拼接（需要序号）  index+1:序号从1开始

    # # 写文件-写进1个文件
    # outfile = open("output/test.txt", "w", encoding="utf-8")
    # outfile.write(result)
    # outfile.close()

    # 写文件-写进多个文件
    outfile = open(path, "w", encoding="utf-8")
    outfile.write(result)
    outfile.close()

keywords = ["数据挖掘", "C语言", "数据库"]
# word_len = len(keywords)
# print(word_len)

headers = {
    "User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/109.0.0.0 Safari/537.36 SLBrowser/9.0.3.1311 SLBChan/103"
}

# range第三个数字：每次累加1
for i in range(0, len(keywords), 1):
    baiduxinwen(keywords[i], headers, i)
    # print(i)