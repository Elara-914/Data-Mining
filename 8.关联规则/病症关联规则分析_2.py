import pandas as pd
df = pd.read_excel('data/中医辨证.xlsx')
df.head()

df['病人症状'].tolist()

symptoms = []
for i in df['病人症状'].tolist():
    symptoms.append(i.split(','))
print(symptoms)

# mlxtend库
from mlxtend.preprocessing import TransactionEncoder
TE = TransactionEncoder()
data = TE.fit_transform(symptoms)
print(data)

import pandas as pd
df = pd.DataFrame(data, columns=TE.columns_)
df.head()

from mlxtend.frequent_patterns import apriori
items = apriori(df, min_support=0.1, use_colnames=True)
print(items)

print(items[items['itemsets'].apply(lambda x: len(x)) >= 2])

from mlxtend.frequent_patterns import association_rules
rules = association_rules(items, min_threshold=0.7)
print(rules)

for i, j in rules.iterrows:
    x = j['antecedents']
    y = j['consequents']
    x = ','.join([item for item in x])
    y = ','.join([item for item in y])
    print(x + ' → ' + y)