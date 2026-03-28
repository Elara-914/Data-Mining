import pandas as pd
df = pd.read_excel('data/中医辨证.xlsx')
df.head()

df['病人症状'].tolist()

symptoms = []
for i in df['病人症状'].tolist():
    symptoms.append(i.split(','))
print(symptoms)

from apyori import apriori
rules = apriori(symptoms, min_support=0.1, min_confidence=0.7)
results = list(rules)

for i in results:
    for j in i.ordered_statistics:
        x = j.items_base
        y = j.items_add
        x = ','.join([item for item in x])
        y = ','.join([item for item in y])
        if x != '':
            print(x + ' → ' + y)

# from mlxtend.preprocessing import TransactionEncoder
# TE = TransactionEncoder()
# data = TE.fit_transform(symptoms)
# print(data)
#
# import