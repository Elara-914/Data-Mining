import re

import requests
# headers = {"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/109.0.0.0 Safari/537.36 SLBrowser/9.0.3.1311 SLBChan/103"}
# url = "https://xueshu.baidu.com/s?wd=数据挖掘&rsv_bp=0&tn=SE_baiduxueshu_c1gjeupa&rsv_spt=3&ie=utf-8&f=8&rsv_sug2=0&sc_f_para=sc_tasktype%3D%7BfirstSimpleSearch%7D"
# result = requests.get(url, headers=headers).text

content = "<span class=\"sc_time\" data-year=\"2006\">2006年</span>"
# 换行不识别，将换行替换
# before(.*?)after
# pattern = "<span class=\"sc_time\" data-year=\"2006\">(.*?)</span>"
pattern = ".*?\"2006\">(.*?)</span>"
# 爬取年份代码
result_2 = re.findall(pattern, content)
print(result_2)