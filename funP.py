

# def total_sum(number):
#     total = 0
#     for i in number:
#         total += i
#     return total
# x = total_sum([10, 20, 30])
# print(x)

# def is_even(num):
#     if num % 2 == 0:
#         return "even"
#     else:
#         return "odd"
# x = is_even(10)
# print(x)




# def create_user(username, password, is_active = True, **extra_fields):
#     return {
#         'username' : username,
#         'password' : password,
#         'is_active' : is_active,
#         'extra' : extra_fields
#     }
# username = input("enter username : ")
# password = input('enter password : ')
# active_input = input('Is active ? (yes/no) : ').lower()
# is_active = True if active_input == 'yes' else False
# role = input("enter role : ")
# age = int(input("enter age : "))

# user = create_user(
#     username,
#     password,
#     is_active,
#     role = role,
#     age = age
# )
# print(user)