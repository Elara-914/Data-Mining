import re
content = "测试文本A123测试文本B456测试文本C"
result = re.findall("\d\d\d", content)  # 爬取数字字符，一个\d一个字符
print(result)  # 结果：列表
print(result[1])
