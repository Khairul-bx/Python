


# def cal_sum(a, b):
#     sum = a + b
#     return sum
# print(cal_sum(20, 30))

# def hello():
#     print("Hello")
# hello()

# def cal_prod(a, b):
#     return a * b
# x = cal_prod(2, 3)
# print(x)

# def cal_pro(a = 2, b = 4):
#     return a * b
# x = cal_pro()
# print(x)


# cities = ['dhaka', 'tangail']
# def length(list):
#     return len(list)
# x = length(cities)
# print(x)


# cities = ['tangail', 'dhaka', 'pabna']
# def element(lst):
#     for i in lst:
#         print(i)
# element(cities)

# def fact(n):
#     fac = 1
#     for i in range(1, n+1):
#         fac *= i
#     print("Factorial is : ", fac)
# n = int(input("enter number : "))
# fact(n)

# def usd_to_bdt(usd):
#     bdt = usd * 120
#     print(usd, "USD=", bdt, "BDT")
# def bdt_to_usd(bdt):
#     usd = bdt / 120
#     print(bdt, "BDT =", usd, "USD")
# while True:
#     print("\nEnter a choice to convert")
#     print("1. BDT to USD")
#     print("2. USD to BDT")
#     print("3. Exit")
#     n = int(input("enter choice : "))
#     if n == 1:
#         bdt = float(input("enter amount in BDT : "))
#         bdt_to_usd(bdt)
#     elif n == 2:
#         usd = float(input("enter amount in USD : "))
#         usd_to_bdt(usd)
#     elif n == 3:
#         print("Program closed")
#         break
#     else:
#         print("Invalid Closed")

# def show(n):
#     if n == 0:
#         return 1
#     else:
#         return n * show(n-1)
# print(show(5))




# def addition(a, b):
#     print("welcome")
#     print("Addition is : ", a + b)
# for i in range(3):
#     a = int(input("enter number : "))
#     b = int(input("enter number : "))
#     addition(a,b)

# def display():
#     print("Welcome")
#     print("-" * 50)
#     message = input("enter message : ")
#     print(message)
# display()


# age = 30 # Global var
# def display(name): # Name is local var
#     age = age + 5
#     age = 20 # Local variable
#     print(f"{name} has age {age}")
#     print(locals())
#     print(age)
#     print(age)

# display('Khairul')
# print("Outside : ", age)


# num = 10 # Global
# def display():
#     global num
#     num = num + 5 # local
#     print("Inside : ", num)
# display()
# print("Outside : ", num)


# def simple_interest():
#     p = float(input("enter principle amount : "))
#     n = float(input("enter time : "))
#     r = float(input("enter interest rate : "))
#     si = (p*n*r) / 100
#     return si
# x = simple_interest()
# print(x)


# def calci(a,b):
#     add = a + b
#     sub = a - b
#     return add, sub
# # print(calci(10, 30))
# n1,n2 = calci(10, 20)
# print("Addition is : ", n1)
# print("Substraction is : ", n2)


# def outer():
#     print("Hello world")
#     def inner():
#         def inner1():
#             def inner2():
#                 pass
#         print("Welcome")
#     inner()
# outer()


# Types of arguments --------------------------


# Positional argument

# def display(name, age):
#     print(f"name is {name} and age is {age}")
# display(20, 'khairul')

# Keyword arguments

# def login(username, password):
#     print(username, password)
# login(username='Khairul', password='1234')

# positional+keyword

# def display(name, age, city):
#     print(name, age, city)
# display("khairul", 20, city='Dhaka') # Positional -> keyword

# Default argument

# def total_cost(items = {} , currency = 'USD'): 
#     total = sum(items.values())
#     print("Total cost is :",total, currency)
# cart = {'apple' : 1.00, 'banana' : 2.00, 'orange' : 1.25}
# total_cost(cart) # Deafault value USD

# Default argument on mutable datatypes

# def add_item(name, employee_data = None):
#     if employee_data is None:
#         employee_data = []
#     employee_data.append(name)
#     print("Updated data is : ", employee_data)
# add_item('kd')
# print(add_item.__defaults__)
# add_item('khairul')
# add_item('BX')


# variable len positional argument

# def addition(*num):
#     sum1 = 0
#     for n in num:
#         sum1 += n
#     return sum1
# print(addition(10, 20, 30))


#  variable len keyword argument

# def user_info(**data):
#     print(data)
# user_info(name = "Khairul", age = 20, city = 'Dhaka')


# var len positional + keyword argument

# def demo(a, b, *args, **kwargs):
#     print(a, b)
#     print(args)
#     print(kwargs)
# demo(1, 2, 3, 4, x = 10, y = 20) # positional -> *args -> keyword -> *kwargs



# lambda function -------------------------------------

# add = lambda x, y : x + y
# print(add(2,3))
# msg = lambda : print("hello world")
# msg()

# Using lambda with sorted

# print(sorted([10, 3, 2, 6, 7, 4, 9]))
# print("Khairul Kd".split()[1])

# def name(nm):
#     return nm.split()[1]
# data = ['Khairul kd', 'Bx xyz', 'Omi zx']
# print(sorted(data, key=name))

# emails = [
#     "a@gmail.com",
#     "b@yahoo.com",
#     "c@gmail.com"
# ]

# data = sorted(emails, key=lambda e: e.split('@')[1])
# print(data)

# result = (lambda a,b : a+b)(3,4)
# print(result)



# Filter ------------------------------

# number = [1, 2, 3, 4, 5, 6, 7, 8]
# result = filter(lambda x : x % 2 == 0, number)
# print(result)


# users = [
#     {"name": "Ali", "active": True},
#     {"name": "Hasan", "active": False},
#     {"name": "Omi", "active": True},
# ]

# active_users = list(filter(lambda u : u['active'], users))
# for user in active_users:
#     print(user)

# data = [23, 22, 36, 54, 59, 90]
# def even(num):
#     return num % 2 == 0
# filter_obj = filter(even, data)
# for ele in filter_obj:
#     print(ele)
# print(list(filter_obj))

# str1 = 'khairul'
# vowel_list = ['a', 'e', 'i', 'o', 'u']
# def vowels(ch):
#     if ch not in vowel_list:
#         return True
# filter_obj = filter(vowels, str1)
# print(list(filter_obj))

# name = 'khairul'
# vowel_list = ['a', 'e', 'i', 'o', 'u']
# filter_obj = filter(lambda x : x in vowel_list, name)
# print(list(filter_obj))

# data = {'kd' : 70, 'bx' : 91, 'bd' : 98, 'khairul' : 90}
# def topper(student) :
#     return data[student] >= 90
# topper_std = list(filter(topper, data))
# for std in topper_std:
#     print(f"{std} got {data[std]}")


# Map --------------------------------------

# number = [1, 2, 3, 4]
# result = map(lambda x : x * x, number)
# print(list(result))

# names = ['khairul', 'islam', 'jony']
# upper_name = list(map(lambda x : x.upper(), names))
# for i in upper_name:
#     print(i)

# users = [
#     {"name": "Ali", "age": 20},
#     {"name": "Hasan", "age": 25},
# ]
# # names = list(map(lambda u : u['name'], users))
# # print(names)

# def name_filter(user):
#     return user.get("name") != ""
# x = list(filter(name_filter, users))
# print(x)


# reduce -----------------------------------

# from functools import reduce

# order = [1200, 400, 200, 500]
# total_amount = reduce(lambda a , b : a + b, order)
# print(f"Total amount : {total_amount}")
 

# partial -----------------------------------

# from functools import partial

# def power(base, exponent):
#     return base ** exponent
# square = partial(power, exponent = 2)
# print(square(5))

# def multiply(a, b):
#     return a * b
# time_10  = partial(multiply, b = 10)
# print(time_10(5))