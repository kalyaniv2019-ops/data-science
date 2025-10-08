###Day9:- 
#1Q) Creating Lists...
# # Empty list
# list1 = []

# # List with elements
# list2 = [1, 2, 3, 4, 5]

# # Mixed data types
# list3 = [1, "Hello", 3.5, True]

# # Using list() constructor
# list4 = list((10, 20, 30))

# print(list1, list2, list3, list4)

#2Q) Accessing Elements in list using python...
# fruits = ["apple", "banana", "cherry", "date"]

# # Indexing
# print(fruits[0])   # apple
# print(fruits[-1])  # date

# # Slicing
# print(fruits[1:3])  # ['banana', 'cherry']
# print(fruits[:2])   # ['apple', 'banana']
# print(fruits[::2])  # ['apple', 'cherry']

#3Q) Modifying Lists in list...
# numbers = [1, 2, 3, 4]

# # Change value
# numbers[1] = 20

# # Add elements
# numbers.append(5)
# numbers.insert(2, 15)  # Insert 15 at index 2

# # Extend list
# numbers.extend([6, 7])
# print(numbers)


#4Q) Removing values in list...

# numbers = [1, 20, 15, 3, 4, 5, 6]

# # Remove by value
# numbers.remove(15)

# # Remove by index
# numbers.pop(2)  # removes element at index 2

# # Remove last element
# numbers.pop()

# # Clear all elements
# numbers.clear()

# print(numbers)


#5Q) 
# Create a list of squares
squares = [x**2 for x in range(1, 6)]
print(squares)  # [1, 4, 9, 16, 25]

# With condition
even_squares = [x**2 for x in range(1, 11) if x % 2 == 0]
print(even_squares)  # [4, 16, 36, 64, 100]

