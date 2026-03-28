transactions = [['A', 'B', 'C'], ['A', 'B'], ['B', 'C'], ['A', 'B', 'C', 'D'], ['B', 'C',
'D']]

from apyori import apriori
rules = apriori(transactions, min_support=0.4, min_confidence=0.8)
# min_support：最⼩⽀持度
# min_confidence：最⼩置信度
results = list(rules)
print(results)
print(type(results[0].ordered_statistics))

for i in results:
    for j in i.ordered_statistics:
        x = j.items_base
        y = j.items_add
        x = ','.join([item for item in x])
        y = ','.join([item for item in y])
        if x != '':
            print(x + ' → ' + y)