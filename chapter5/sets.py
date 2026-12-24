
e = set()#dont use {} to create an empty set , it will create an empty dictinary
#in set every elemet is unique, no element is repeated
s={1,5,6,5,2,3,"harry"}
print(s,type(s))
s.add(77)
print(s,type(s))
#sets are unordered, unindexed,no duplicate value
s.remove(1)#removes the element form the set
print(s)
s.pop()#removes a random element from the set
print(s)
s.clear()#empties the set s
print(s)