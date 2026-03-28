import pandas as pd
df = pd.read_excel("data/客户价值数据表.xlsx")
print(df.head())

x = df[["历史贷款金额", "贷款次数", "学历", "月收入", "性别"]]
y = df["客户价值"]

from sklearn.linear_model import LinearRegression
rege = LinearRegression()
rege.fit(x, y)

import statsmodels.api as sm
x2 = sm.add_constant(x)
est = sm.OLS(y, x2).fit()
print(est.summary())