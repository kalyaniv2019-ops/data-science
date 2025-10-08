def minmax(data):
    smallest = data[0]
    largest = data[0]

    
    for num in data:
        if num < smallest:
            smallest = num
        if num > largest:
            largest = num

    return smallest, largest


list_ = [5, 2, 9, 1, 7]
result = minmax(list_)
print("Smallest number:", result[0])
print("Largest number:", result[1])
