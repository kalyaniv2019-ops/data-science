###Day7:-
#1Q) loops in python...
# a = 0
# while a < 10:
#     print("Welcome to portable",a)
#     a = a+1


#2Q)store odd numbers from 0 to 100 in a list    
# a = 0
# odd_numbers = []
# while a < 100:
#      if a%2 != 0:
#          odd_numbers.append(a)
#          print(odd_numbers)
#      a = a + 1
    
#3Q) output = {2:4,4:16,6:36,....100:}
# squares = {x: x**2 for x in range(2, 101, 2)}
# print(squares)


#4Q) build a function should print 4x1=4 4x2=8 4x3=8... 
# def multiplication_table(number, upto):
#     for i in range(1, upto + 1):
#         print(f"{number} x {i} = {number * i}")

# # Example usage: multiplication table of 4 up to 10
# multiplication_table(4, 10)


# #4) input:- letters=[A,B,C,D,E,F,G,H] output:-l1=[A,C,E,G],L2=[B,D,F,H]
# letters = ['A','B','C','D','E','F','G','H']

# # Using slicing
# l1 = letters[0::2]  # Start at index 0, take every 2nd element
# l2 = letters[1::2]  # Start at index 1, take every 2nd element

# print("l1 =", l1)
# print("l2 =", l2)



#5Q) WAP A python function which takes a input of a number and calculates the sum of n natural numbers...
# def sum_natural_numbers(n):
#     return n * (n + 1) // 2  # integer division

# # Input from user
# num = int(input("Enter a number: "))
# total = sum_natural_numbers(num)
# print(f"Sum of first {num} natural numbers is {total}")


# #6) input = [1,2,5,7,10]                   output =[8,12,9,20,50] by using loops in python...
input_list = [1, 2, 5, 7, 10]
# Corresponding multipliers to get the required output
multipliers = [8, 6, 1.8, 20/7, 5]

output_list = []

for i in range(len(input_list)):
    output_list.append(int(input_list[i] * multipliers[i]))  # convert to int if needed

print(output_list)


# l1 = [1,2,3,4,5]
# l2 = [6,7,8,9,10]
# add_list = []
# for i in range(5):
#     add = l1[i] +l2[i]










        
# #7) input = "mississippi"    output = {m:1,i:4,s:4,p:2}
# count_dict =()

# l1 = list("mississippi")
# for alphabet in l1:
#  count_dict[alphabet] = l1.count(alphabet)
#  print(count_dict)




    


    

# #8) input = ["dog","f","horn","fight"]   output = {"dog":3,"f":1,"horn":4,"fight":5}
# count = {}
# for i in ['dog','g','fight']:
#    count[i] = len(i)
#    print(count)
   




# list = []
# seq = range()
# for i in range(2,10,2):
#    print(i)