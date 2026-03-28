import matplotlib.pyplot as plt
import pandas as pd

a = 0     #90分以上数量
b = 0     #80-90分以上数量
c = 0     #70-80分以上数量
d = 0     #60-70分以上数量
e = 0     #60分以下数量
score_max = 0
score_min = 100

data = pd.read_excel("data/stu_score.xlsx")
score = data["成绩"]
for i in range(0, len(score)):
    score0 = int(score[i])

    if score0 >= 90:  # 统计90分以上数量
        a = a + 1
    elif score0 >= 80:  # 统计80分以上数量
        b = b + 1
    elif score0 >= 70:  # 统计70分以上数量
        c = c + 1
    elif score0 >= 60:  # 统计60分以上数量
        d = d + 1
    else:  # 统计60分以下数量
        e = e + 1

# score.dropna()

fig = plt.figure()
ax = fig.add_axes([0, 0, 1, 1])

plt.rcParams['font.sans-serif'] = ['SimHei']  # 修改字体
major = ["不及格", "及格", "一般", "良好", "优秀"]
num = [e, d, c, b, a]

# 柱形图
# ax.bar(major, num)
# 饼图
ax.pie(num, labels=major)
plt.show()