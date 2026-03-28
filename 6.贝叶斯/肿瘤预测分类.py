import pandas as pd
df = pd.read_excel('data/肿瘤数据.xlsx')
print(df.head())  # df.head()⽤来展示前五⾏数据

# 划分特征变量和⽬标变量
x = df.drop(columns='肿瘤性质')  # drop()函数删除“肿瘤性质”这⼀列
y = df['肿瘤性质']

# 划分训练集和测试集
from sklearn.model_selection import train_test_split
x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.2, random_state=1)

# 模型搭建 ⻉叶斯模型（naive_bayes）
from sklearn.naive_bayes import GaussianNB
nb_clf = GaussianNB()  # ⾼斯朴素⻉叶斯模型:应⽤场景最为⼴泛,适⽤于任何连续数值型的数据集
nb_clf.fit(x_train, y_train)

# 模型预测
y_pred = nb_clf.predict(x_test)
print(y_pred[:100])

# 汇总
a = pd.DataFrame()
a['预测值'] = list(y_pred)
a['实际值'] = list(y_test)
# print(a.head())
df.to_excel('data/肿瘤预测分类.xlsx', index=False)
# , float_format='0.00'
# style='Calibri', 指定字体；
# font_color='black',指定字体颜色；
# border='thin',指定边框样式（细边框）；
# format='0.00',设置数字格式（小数点后两位）  --！--出错

# 查看预测准确度
from sklearn.metrics import accuracy_score
score = accuracy_score(y_pred, y_test)
print(score)




#
# df.to_excel参数
# df.to_excel() 方法用于将DataFrame对象导出到Excel文件。以下是一些常用的参数及其说明：12
#
# excel_writer：字符串或ExcelWriter对象，指定输出路径和文件名。如果只提供文件名，则默认与Python脚本存放在同一目录下。
# sheet_name：字符串，默认为'Sheet1'，指定Excel工作表的名称。
# na_rep：字符串，默认为空字符串('')，用于表示缺失值。
# float_format：字符串，默认为None，用于格式化浮点数的字符串。
# columns：序列，默认为None，指定要写入的列。
# header：布尔值或字符串列表，默认为True，指定是否写出列名。如果是字符串列表，则视为列名的别名。
# index：布尔值，默认为True，指定是否写入行名（索引）。
# index_label：字符串或序列，默认为None，用于设置索引列的列名。
# startrow：整数，默认为0，指定从Excel文件的哪一行开始写入数据。
# startcol：整数，默认为0，指定从Excel文件的哪一列开始写入数据。
# engine：字符串，默认为None，指定用于写入Excel文件的引擎，如'openpyxl'或'xlsxwriter'。
# merge_cells：布尔值，默认为True，指定是否将MultiIndex和Hierarchical行写为合并的单元格。
# encoding：字符串，默认为None，用于指定文件的编码格式。
# inf_rep：字符串，默认为'inf'，用于表示无穷大。
# verbose：布尔值或整数，默认为True，指定是否打印详细的写入信息。
# freeze_panes：元组(长度为2的整数)，默认为None，指定要冻结的Excel单元格区域。