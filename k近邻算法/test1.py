from numpy import *
# 模拟训练数据——四行六列
train_data = array([
    [1, 2, 3, 4, 5, 6],  # A类
    [7, 5, 4, 1, 7, 5],  # B类
    [4, 7, 6, 5, 3, 8],  # C类
    [5, 2, 3, 4, 9, 4],  # D类
])
# 每一行就是一个类型
labels = ["A", "B", "C", "D"]
# 模拟测试数据
test_data = array([1, 5, 8, 6, 4, 7])
def knn(test_data, train_data, labels):
    train_data_lines = train_data.shape[0]
    test_data = tile(test_data, (train_data_lines, 1))
    dif_value = test_data - train_data
    square_value_1 = dif_value**2
    line_num = square_value_1.sum(axis=1)
    square_value_2 = line_num**0.5
    sortdistance = square_value_2.argsort()
    return labels[sortdistance[0]]

res = knn(test_data,train_data,labels)
print(res)