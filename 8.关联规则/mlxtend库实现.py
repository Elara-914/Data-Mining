transactions = [['A', 'B', 'C'], ['A', 'B'], ['B', 'C'], ['A', 'B', 'C', 'D'], ['B', 'C',
'D']]

from mlxtend.preprocessing import TransactionEncoder
TE = TransactionEncoder()
data = TE.fit_transform(transactions)
print(data)

import pandas as pd
df = pd.DataFrame(data, columns=TE.columns_)
print(df)

from mlxtend.frequent_patterns import apriori
items = apriori(df, min_support=0.4, use_colnames=True)
print(items)
items['itemsets'].apply(lambda x: len(x))
print(items[items['itemsets'].apply(lambda x: len(x)) >= 2])

from mlxtend.frequent_patterns import association_rules
rules = association_rules(items, min_threshold=0.8)
print(rules)

for i, j in rules.iterrows():
 x = j['antecedents']
 y = j['consequents']
 x = ', '.join([item for item in x])
 y = ', '.join([item for item in y])
 print(x + ' → ' + y)