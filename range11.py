###Day11:-
#1Q) Creating range in python...


# list = []
# for i in range(2,10,2):
#   print(i)


#2Q) square of all the number from 1 to 100...

# for i in range(1,100):
#    print(i**2)


#3Q)square of all the number from 1 to 50...
# squares = [num*2 for num in range(1,51)]
# print(squares)

#4Q) write a program & alphabet by using range in python... 

# l1 = list("mississippi")
# for alphabet in l1:
#   count_dict[alphabet] = l1.count(alphabet)
#   print(count_dict)          ### Wrong code...>>>

#5Q) output = {0:0, 1:1, 2:4, 3:9, 4:16, 5:25..........9:81}
# square = {}
# for i in range(10):
#      square[i] = i**2
# print(square)
                                   #@shortcut method
# sq_dict = {num : num**2 for num in range(10)}
# print(sq_dict)

#6Q)output =  ['VENICE', 'TOKYO', 'DELHI', 'DUBAI', 'CHENNAI', 'BENGULURU', 'SAO PAULO', 'MUNICH']
# cities = ["Venice","tokyo","delhi","dubai",
#            "chennai","benguluru","sao paulo","munich"]
# upper = []
# for i in cities:
#      upper.append(i.upper())
# print(upper)

#7Q) output = ['venice', 'tokyo', 'delhi', 'dubai', 'chennai', 'benguluru', 'sao paulo', 'munich']
# cities = ['VENICE', 'TOKYO', 'DELHI', 'DUBAI', 'CHENNAI', 'BENGULURU', 'SAO PAULO', 'MUNICH']
# lower_1 = [i.lower() for i in cities]
# print(lower_1)


#8Q)output= [100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100]
# ones_1 = [100 for i in range(20)]
# print(ones_1)


#9Q)output= {0: 0, 1: 0, 2: 0, 3: 0, 4: 0, 5: 0, 6: 0, 7: 0, 8: 0, 
# 9: 0, 10: 0, 11: 0, 12: 0, 13: 0, 14: 0, 15: 0, 16: 0, 17: 0, 18: 0, 19: 0}
# ones_1 = {i:0 for i in range(20)}
# print(ones_1)


#10Q) break...
# print([x**2 for x in range(20) if x%2 == 0])

# print([x for x in range(20) if x%2 == 0])

# cities = ["benguluru","surat","mumbai","delhi","chennai","warangal","tokyo"]
# for i in cities:
#      print("Current City:", i)
#      if i == "chennai":
#          break
    

#11Q)input = [[10,20,30,],50,[20,10],"Tokyo"[20]]  --->> Nested list
               # idx0     idx1  idx2  idx3
       #output = [10,20,30,50,20,10,20].....

# numbers_ = [[10,20,30,],50,[20,10],[20]]
# for i in numbers_:

#      if type(i) == int:
#          print(i)
#      else:
#          for j in i:
#              print(j)  #flataining nested list



#12Q) output = 
nums = (1,4,9,16,25,36,49,64,81,100)
x = 25
i = 0
while i<len(nums):
     if (nums[i] == x):
         print("found at idx",i)
     else:
         print("finding")
         i += 1
        
        

















    


    



