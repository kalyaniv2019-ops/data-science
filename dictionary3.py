###Day3:-
'''#1) Values
data = {1:'Satyam',2:'Narmada',3:'Kalyani',4:'Manoj',5:'Rahul'}
print(data.values())

#2) Keys
print(data.keys())

#3) Pop(remove)
data.pop(3)
print(data)

#4) Popitem
data.popitem()
data.popitem() 
print(data)

#5) Copy()
sample_dict: dict = {0:['a','b'],1:['c','d']}
my_copy: dict = sample_dict.copy()

print(sample_dict)
print(my_copy)

         
print(id(sample_dict))
print(id(my_copy))

           
my_copy[0][0] = '!!!'
print(sample_dict)
print(my_copy)

#6) Get()
users: dict = {0:'Mimmi',1:'Janu',2:'Sonu',3:'Rani'}
print(users.get(1))
print(users.get(2))
print(users.get(3))
print(users.get(0))
print(users.get(999))
print(users.get(999,'Missing!'))

#7) Setdefault()
users: dict = {0:'Red',1:'Black',2:'Green',3:'Blue'}
print(users.setdefault(0, '???'))
print(users.setdefault(999, '???'))
print(users.setdefault(333))
print(users.setdefault(555, 'empty'))
print(users)

#8) Clear()
customers: dict = {0:'Ravi',1:'Raju',2:'Rakesh',3:'Rajesh'}
customers.clear()
print(customers)

#9) fromkeys()
people: list[str] = ['fan','box','bag']
users: dict = dict.fromkeys(people)
print(users)

users: dict = dict.fromkeys(people,'unknown')
print(users)

#10) items()
users: dict = {0:'phone',1:'laptop',2:'charger',3:'wire'}
print(users.items())

for k, v in users.items():
    print(k,v)


people: dict = {0:'shiva',1:'ganesh',2:'venky',3:'sai'}
print(people.items())

for i, j in people.items():
    print(i,j)

#11) update()
users: dict = {0:'pen',1:'pencil',2:'pin',3:'pan'}
print(users.update({0:'pull', 4:'pool', 5:'pad'}))
print(users)
#old method [pipe line or unioun operator]
users: dict = {0:'aaa',1:'bbb',2:'ccc',3:'ddd'}
print(users | {111:'eee',222:'fff',333:'ggg'} )

users |= {111:'eee',222:'fff',333:'ggg'}
print(users)'''

#1Q) Creating a dictionary in python 
# Creating an empty dictionary
# empty_dict = {}
# print(empty_dict)
# # Creating a dictionary with key-value pairs
# my_dict = {
#     "brand": "Ford",
#     "model": "Mustang",
#     "year": 1964
# }
# print(my_dict)

#2Q) Accessing Dictionary Elements in python 
# person = {"name": "Alice", "age": 25}
# print(person["name"])
# print(person.get("age"))
# print(person.get("city", "Not found"))


#3Q)Adding & Updating values in dictionary
# users = {"name": "Soni", "school": "satyam","class": "second","city": "hyd","rollno": 21,"section":"B"}
# users["total"] = 452
# users["age"] = 22
# users["name"] = "Sanaa"
# print(users)

#4Q) Removing values & items in dictionary... 
# person = {"name": "Alice", "age": 25, "city": "New York"}
# print(person.update({"name": "naresh", "age": 26}))
# print(person.pop("age"))
# del person["name"]
# person.clear()
# print(person)


#5Q) Looping Through Dictionaries
person = {"name": "Alice", "age": 25, "city": "New York", 
"school": "satyam", "class": "second", "rollno": 21, "section":"B"}
for key in person:
    print("keys in dict", key)

# Values
for value in person.values():
    print("values in dict", value)

# Key and Value
for key, value in person.items():
    print(key, ":", value)






























