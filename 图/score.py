import pandas as pd

from pyecharts import options as opts
from pyecharts.charts import Bar
from pyecharts.faker import Faker

stu_data = pd.read_excel("data/stu_score.xlsx")
# stu_id = data["学号"]
# score = data["成绩"]
print(stu_data["学号"])
print(stu_data["成绩"])
print(len(stu_data["成绩"]))
print(stu_data["成绩"].iloc[1])
# print(str(stu_data["学号"].iloc[1])[12:13])
num5 = 0
num6 = 0
num7 = 0
num1 = 0

for i in range(0, len(stu_data["成绩"]), 1):
    if(stu_data["成绩"].iloc[i] >= 80):
        if(str(stu_data["学号"].iloc[i])[12:13] =="5"):
            num5 = num5 + 1
        elif(str(stu_data["学号"].iloc[i])[12:13] =="6"):
            num6 = num6 + 1
        elif (str(stu_data["学号"].iloc[i])[12:13] == "7"):
            num7 = num7 + 1
        elif (str(stu_data["学号"].iloc[i])[12:13] == "1"):
            num1 = num1 + 1

numArr = []
numArr.append(num5)
numArr.append(num6)
numArr.append(num7)
numArr.append(num1)

print(numArr)

c = (
    Bar()
    # x轴
    .add_xaxis(["五班", "六班", "七班", "一班"])
    # y轴
    .add_yaxis("成绩", [num5, num6, num7, num1])

    .set_global_opts(
        title_opts=opts.TitleOpts(title="大学计算机优秀成绩", subtitle=">=80")
    )
    .render("score.html")
)
