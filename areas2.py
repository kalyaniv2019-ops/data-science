###Day2:-
#1)How to Calculate the volume of a sphere in python..., 4/3 pie r^2
# import math
# def volsphere(radius):
#     result = (4/3)*math.pi*radius*radius
#     return result

# print("Volume of sphere is:",volsphere(1)) #1st code

# from math import pi
# def sphere_vol(radius):
#     return (4/3) * (pi * radius)
# print(sphere_vol(6))                  #2nd code


import math

def calculate_sphere_volume(radius):
  """
  Calculates the volume of a sphere given its radius.

  Args:
    radius: The radius of the sphere (float or int).

  Returns:
    The volume of the sphere (float).
  """
  if radius < 0:
    raise ValueError("Radius cannot be negative.")
  volume = (4/3) * math.pi * (radius ** 3)
  return volume

# Example usage:
radius1 = 7
volume1 = calculate_sphere_volume(radius1)
print(f"The volume of a sphere with radius {radius1} is: {volume1:.2f}")

radius2 = 12.5
volume2 = calculate_sphere_volume(radius2)
print(f"The volume of a sphere with radius {radius2} is: {volume2:.2f}")



#2)Calculate volume of a cuboid...
# print("Enter length,breadth and height of a cuboid")
# l,b,h = float(input()),float(input()),float(input())
# v = l*b*h
# print("volume is", v)                    #1st code

# def volcuboid(l,w,h):
#      result = l*w*h
#      return result
# print("Volume of cuboid is:", volcuboid(2,3,4))  #2nd code


#3)Calculate Distances between two points...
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


#4)  Calculate Euclidean Distance (Standard Library) 

# import math

# p = [3, 3]
# q = [6, 12]

# distance = math.dist(p, q)
# print(f"Euclidean distance using math.dist(): {distance}")


#5) Calculate Euclidean Distance (Manual Implementation)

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



