import math
movie_data = {
    "功夫熊猫": [45, 2, 9, "喜剧片"],
    "叶问3": [21, 17, 5, "喜剧片"],
    "二次曝光": [54, 9, 11, "喜剧片"],
    "代理情人": [39, 0, 31, "爱情片"],
    "新步步惊心": [5, 2, 57, "爱情片"],
    "谍影重重": [3, 2, 65, "动作片"],
    "美人鱼": [2, 3, 55, "动作片"],
    "宝贝当家": [6, 4, 21, "喜剧片"],
}
print(movie_data)

# 测试样本 唐探: [23, 3, 17, "?片"]
# 求数据集中所有数据的距离
x = [23, 3, 17]
KNN = []
for key, v in movie_data.items():
    d = math.sqrt((x[0] - v[0]) ** 2 + (x[1] - v[1]) ** 2 + (x[2] - v[2]) ** 2)
    KNN.append([key, round(d, 2)])
# 输出所用电影到 唐人街探案的距离
print(KNN)

# 按照距离大小进行递增排序
KNN.sort(key=lambda dis: dis[1])


KNN = KNN[:5]
print(KNN)

labels = {"喜剧片": 0, "动作片": 0, "爱情片": 0}
for s in KNN:
    label = movie_data[s[0]]
    labels[label[3]] += 1
labels = sorted(labels.items(), key=lambda l: l[1], reverse=True)
print(labels, labels[0][0], sep='\n')