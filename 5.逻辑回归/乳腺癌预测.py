import pandas as pd
# import sklearn.datasets
# 只是两个引入方法，一样
from sklearn import datasets

# 赋值
cancer_data = datasets.load_breast_cancer()
# load_breast_cancer()：获取乳腺癌数据集，sklearn里还有很多数据集
# print(cancer_data)

# 创建dataframe对象
x = pd.DataFrame(cancer_data.data, columns=cancer_data.feature_names)
y = pd.DataFrame(cancer_data.target, columns=["是否乳腺癌"])
# columns:列
print(x)
print(y)