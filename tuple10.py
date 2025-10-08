###Day10:- 
#1Q)Creating Tuples... 
# # Empty tuple
# t1 = ()

# # Tuple with elements
# t2 = (1, 2, 3, 4)

# # Tuple with mixed types
# t3 = (1, "Alice", 3.5, True)

# # Single element tuple (note the comma!)
# t4 = (5,)

# # Using tuple() constructor
# t5 = tuple([1, 2, 3])

# print(t1,t2,t3,t4,t5)

#2Q) Accessing Tuple Elements...
# t = (10, 20, 30, 40, 50)

# print(t[0])  # First element
# print(t[-1]) # Last element
# print(t[1:4]) # Slicing (20,30,40)


#3Q) Updating Tuples...
# t = (1, 2, 3)
# t_list = list(t)
# t_list[0] = 100
# t = tuple(t_list)
# print(t)  # (100, 2, 3)

#4Q) Looping Through Tuple...
# t = ('a', 'b', 'c', 'd')

# # Using for loop
# for item in t:
#     print(item)

# # Using index
# for i in range(len(t)):
#     print(t[i])


#5Q) Sorting Tuple...
t = (3, 1, 4, 2)

# Tuples are immutable, so create sorted list
sorted_t = tuple(sorted(t))
print(sorted_t)  # (1, 2, 3, 4)





 














# v = (12,34)
# print(v.index(12))
# print(v.count(34))
# print(len(v))


# v = (12,[3,4,5])
# print(v[1].add('5'))
# print(v)

# print(id(age))
# print(id(v))
# print(id(v[0]))

