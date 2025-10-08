###Day6:-

#1Q)WAFunction which takes any two numbers as a input and the operations  as the input and return the result...
# def calculator(num1, num2, operation):
#     if operation == "add":
#         return num1 + num2
#     elif operation == "sub":
#         return num1 - num2
#     elif operation == "mul":
#         return num1 * num2
#     elif operation == "div":
#         if num2 != 0:
#             return num1 / num2
#         else:
#             return "Error: Division by zero"
#     else:
#         return "Invalid operation"

# # Example usage
# print(calculator(10, 5, "add"))  # 15
# print(calculator(10, 5, "sub"))  # 5
# print(calculator(10, 5, "mul"))  # 50
# print(calculator(10, 5, "div"))  # 2.0

#2Q) Check if a number is negative
# num = -7

# if num < 0:
#     print("The number is Negative")
# else:
#     print("The number is Not Negative")

#3Q) Check Positive, Negative, or Zero
# num = int(input("Enter a number: "))

# if num > 0:
#     print("Positive number")
# elif num < 0:
#     print("Negative number")
# else:
#     print("Zero")


#4Q) 
numbers = [10, -3, 5, -8, 0, 12]

for n in numbers:
    if n < 0:
        print(n, "is Negative")
    else:
        print(n, "is Not Negative")
    










