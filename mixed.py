

# users = ["  Ali ", "hasan", "", "Rahim ", None, "karim"]
# user_list = [
#     user.strip().capitalize()
#     for user in users
#     if user is not None and user.strip() != ""
# ]
# print(user_list)



# emails = [
#   "a@gmail.com", "b@gmail.com",
#   "a@gmail.com", "c@gmail.com"
# ]

# unique = []
# seen = set()
# for user in emails:
#     if user not in seen:
#         unique.append(user)
#         seen.add(user)
# print(unique)
# print("number of unique email : ", len(unique))



# products = {
#   "apple": 120,
#   "banana": 60,
#   "orange": 80
# }
# total = sum(products.values())
# max_item = max(products, key=products.get)
# max_price = products[max_item]
# print("Total Price : ", total)
# print("Most expensive item : ", max_item, max_price)



# logs = [
#   {"user": "ali", "status": "success"},
#   {"user": "ali", "status": "fail"},
#   {"user": "hasan", "status": "fail"},
#   {"user": "ali", "status": "fail"},
# ]

# fail_count = {}
# for log in logs:
#     if log['status'] == 'fail':
#         user = log['user']
#         if user in fail_count:
#             fail_count[user] += 1
#         else:
#             fail_count[user] = 1
# print(fail_count)