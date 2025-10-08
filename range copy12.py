#1Q) range copy...
# list = []
# for i in range(2,10,2):
#   print(i)


#2Q) square of all the number from 1 to 100...
# for i in range(1,100):
#    print(i**2)
   

#3Q) square of all the number from 1 to 50...
# squares = []
# for num in range(1,51):
#     squares.append(num**2)
#     print(squares)

    #shortcut
squares = [num*2 for num in range(1,51)]
print(squares)




