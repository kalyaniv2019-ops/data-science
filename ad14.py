###Day14:-
#Obeject Oriented Programming...also called oops...everything in python is an object...

# cities = ["Venice", "Tokyo", "Delhi","Chennai","Benguluru","Sao Paulo", "Munich"]


# numbers =[12,23,80,65,3]

# class Rectangle:
#     def __init__(self, length, breadth):  #init mens initialation
    
#         self.length = length
#         self.breadth = breadth

        

#     def getlength(self):
#         return self.length   ##my_rectanglegetlength()-->getlength(myrectangle)
    

#     def getbreadth(self):

#         return self.breadth
    

#     def areaRect(self):
#         return self.length * self.breadth 
    

#     my_rectangle = Rectangle(10,10) #Rectangle(my rec,10,10) that is the use of self
#     oth_rectangle = Rectangle(5,5) 

#     print(type(numbers))
#     print(type(Rectangle))

#     a = my_rectangle.areaRect()
# print(a_)
             
#     b = oth_rectangle.areaRect()
# print(b_) 


#1Q)ASS:- create a point using a class and show the x value and y value...
# class point:


#     def __init__(self,x,y):
#         self.x = x
#         self.y = y



#     def distance(self, oth_point):      #set_1.intersection(set_2) = point_1.dist(point_2)
    
#      return((oth_point.x - self.x)**2 + (oth_point.y-self.y)**2)**0.5


# p1  = point(1,2)
# p2 = point(3,5)
# print(p1.distance(p2))



import shapely

v = shapely.point(1,2) #contains all geometrical 
u = shapely.point(3,5)

print(v.diatance(u))