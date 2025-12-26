order_1 = 'apple', 'orange', 'banana'
order_2 = 'apple', 'pear', 'orange'

set1 = set(order_1)
set2 = set(order_2)

unique1 = set1.difference(set2)
unique2 = set2.difference(set1)

print(unique1)
print(unique2)

intersect = set1.intersection(set2)
print(intersect)

order3 = set1.union(set2)
print(order3)