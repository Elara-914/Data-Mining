import requests

keywords = ["数据库", "数据挖掘", "软件工程"]
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/109.0.0.0 Safari/537.36 SLBrowser/9.0.3.1311 SLBChan/103"
}
url = "https://www.baidu.com/s?rtt=1&bsst=1&cl=2&tn=news&ie=utf-8&word=数据挖掘"

def baiduxinwen(url, headers, index):
    result = requests.get(url, headers=headers).text
    # print(result)
    # print("text"+str(index+1))  # 数组拼接
    path = "output/result"+str(index+1)+".txt"  #定义路径  拼接

    # 写文件
    outfile = open(path, "w", encoding="utf-8")
    outfile.write(result)
    outfile.close()

for i in range(0, len(keywords), 1):
    # 函数调用-传参数
    # baiduxinwen(url, headers, i)  #url是写死的，只有一个值，要使url可变化
    keyword = keywords[i]
    # 拼接2
    url = "https://www.baidu.com/s?rtt=1&bsst=1&cl=2&tn=news&ie=utf-8&word="+keyword
    baiduxinwen(url, headers, i)