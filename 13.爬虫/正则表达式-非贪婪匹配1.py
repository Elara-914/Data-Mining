import re
# 非贪婪匹配(.*?)
content = "测试文本A软件工程测试文本B测试文本A软件工程测试文本B测试文本A软件工程测试文本B测试文本A软件工程测试文本B"  # 内容
pattern = "测试文本A(.*?)测试文本B"  # 规则
result = re.findall(pattern, content)
print(result)
