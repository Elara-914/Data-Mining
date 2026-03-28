# sub函数
import requests
import re
headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/109.0.0.0 Safari/537.36 SLBrowser/9.0.3.1311 SLBChan/103"}
url = "https://xueshu.baidu.com/s?wd=数据挖掘&rsv_bp=0&tn=SE_baiduxueshu_c1gjeupa&rsv_spt=3&ie=utf-8&f=8&rsv_sug2=0&sc_f_para=sc_tasktype%3D%7BfirstSimpleSearch%7D"
content = requests.get(url, headers=headers).text
# print(content)
pattern = "<div class=\"c_abstract\">.*?分类算法是(.*?)中的最重要的技术之一."
result = re.findall(pattern, content, re.S)
print(result)

# 法1
result = re.sub("<em>", "", result[0])  #替换"<em>"为""
print(result)
result = re.sub("</em>", "", result)
print(result)

# 法2
word = "*数据挖掘"
word_2 = re.sub("[*]", "", word)  #替换"*"为"",*要[]起来
print(word_2)