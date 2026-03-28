import requests
import re
content = "测试文本A<html></html>ABC软件工程<h1></h1>"
# pattern = "测试文本A<html></html>ABC(.*?)<h1></h1>"
# 简便替换(代码太长，将前面替换.*?，只留所求数据前几个字符)
pattern = ".*?ABC(.*?)<h1></h1>"
result = re.findall(pattern, content)
print(result)