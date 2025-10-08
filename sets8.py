###Day8:-
#1Q) Creating sets...
# # Empty set
# s1 = set()

# # Set with elements
# s2 = {1, 2, 3, 4, 5}

# # From list or tuple
# s3 = set([1, 2, 2, 3, 4])
# s4 = set((5, 6, 6, 7))

# print(s1)  # set()
# print(s2)  # {1, 2, 3, 4, 5}
# print(s3)  # {1, 2, 3, 4}  (duplicates removed)
# print(s4)  # {5, 6, 7}


#2Q) Accessing Elements in sets...

# s = {10, 20, 30, 40}

# # Iterate through set
# for item in s:
#     print(item)

# # Check membership
# print(20 in s)  # True
# print(50 in s)  # False

#3Q) Adding elements in sets...
# s = {1, 2, 3}

# # Add single element
# s.add(4)
# print(s)  # {1, 2, 3, 4}

# # Add multiple elements
# s.update([5, 6, 7])
# print(s)  # {1, 2, 3, 4, 5, 6, 7}

# # Add elements from another set
# s.update({8, 9})
# print(s)  # {1, 2, 3, 4, 5, 6, 7, 8, 9}


#4Q) Removing elements in sets...
# s = {1, 2, 3, 4, 5}

# s.remove(3)  # Remove element, raises error if not found
# print(s)

# s.discard(10)  # Remove element if exists, no error if not
# print(s)

# # Remove and return an arbitrary element
# removed = s.pop()
# print("Removed:", removed)
# print(s)

# # Clear all elements
# s.clear()
# print(s)  # set()



#5Q) Subset, Superset, and Disjoint in sets...
A = {1, 2, 3}
B = {1, 2, 3, 4, 5}
C = {6, 7}

print(A.issubset(B))  # True
print(B.issuperset(A)) # True
print(A.isdisjoint(C)) # True (no common elements)




