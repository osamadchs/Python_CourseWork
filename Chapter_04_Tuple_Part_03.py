a = (1, 2, 5)
print(type(a))


b = (1)
print(type(b)) #this is not a tuple, it is an integer

c = (1,) #this is a tuple
print(type(c))

print(a)
d= a.count(2) #count method counts the number of occurrences of a specific element in the tuple
print(d)


e = a.index(5) #index method returns the index of the first occurrence of a specific element in the tuple
print(e)


print(len(a)) #len method returns the number of elements in the tuple
