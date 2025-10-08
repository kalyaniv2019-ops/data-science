###Day4:-

#1Q)Calculate Distances between two points...
# import math 
# X1 = int(input('Enter a number: '))
# Y1 = int(input('Enter a number: '))
# X2 = int(input('Enter a number: '))
# Y2 = int(input('Enter a number: '))
# p1 = [X1,Y1]
# p2 = [X2,Y2]
# distance = math.sqrt(((p1[0]-p2[0])**2)+((p1[1]-p2[1])**2))
# print(distance)                          #1st code

# x1, y1, x2, y2 = map(int, input("Enter coordinates x1 y1 x2 y2: ").split())
# print(((x2-x1)**2 + (y2-y1)**2)**0.5)         #2nd code


#2Q)  Calculate Euclidean Distance (Standard Library) 

# import math

# p = [3, 3]
# q = [6, 12]

# distance = math.dist(p, q)
# print(f"Euclidean distance using math.dist(): {distance}")


#3Q) Calculate Euclidean Distance (Manual Implementation)

# import math

# def euclidean_distance_manual(point1, point2):
#     """Calculates the Euclidean distance between two points."""
#     if len(point1) != len(point2):
#         raise ValueError("Points must have the same number of dimensions")

#     sum_sq_diff = 0
#     for i in range(len(point1)):
#         sum_sq_diff += math.pow(point1[i] - point2[i], 2)
#     return math.sqrt(sum_sq_diff)

# p1 = [3, 4]
# p2 = [4, 3]

# distance = euclidean_distance_manual(p1, p2)
# print(f"Euclidean distance (manual): {distance}")


#4Q) euclidean distance between two points = ((x2-x1)^2 + (y2-y1)^2)*0.5 

# import math

# def eucldistance(x1,x2,y1,y2):
#     result =  math.sqrt(((x2-x1)**2) + ((y2-y1)**2))
#     return result


# print(eucldistance(2,4,2,4))      #1st code



# Euclidean distance between two points (x1, y1) and (x2, y2)

# x1, y1 = 1, 2
# x2, y2 = 4, 6

# # Correct formula
# distance = ((x2 - x1)**2 + (y2 - y1)**2) ** 0.5

# print("Euclidean Distance:", distance)     #2nd code



def calc_sum(a,b):
     result = a+b
     return result
print(calc_sum(5,5))

def calc_sub(c,d):
     result = c-d
     return result
print(calc_sub(10,4))

def print_hello():
     print("hello")





         #2) euclidean distance  person(1,2), D1(2,3), D2(8,11)

# import math

# def eucldistance(x1,x2,y1,y2):
# result




