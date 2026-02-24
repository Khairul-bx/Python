

# l = [10, 20, 30, 40]
# print(l)
# print(len(l))

# l = [10, 20, 30, 40]
# sum = 0
# for i in range(len(l)) :
#     sum += l[i]
# print("Sum is : ", sum)



# l = [10, 20, 30, 40]
# i = 0
# while i < len(l):
#     print(l[i])
#     i += 1

# l = [1, 2, 3, 4, 5]
# res = 0
# for i in range(len(l)):
#     res += l[i]
# print(res)

# l = [1, 2, 3, 4, 5, 6, 9]
# count = 0
# for n in l:
#     if n % 2 == 0 :
#         count += 1
# print(count)

# l = [10, 5, 25, 8]
# maximum = 0
# for n in range(len(l)):
#     if l[n] > maximum:
#         maximum = l[n]
# print(maximum)

# l = [1, 2, 3, 4]
# rev = []
# for n in range(len(l)-1, -1, -1):
#     rev.append(l[n])
# print(rev)

# l = [1, 2, 2, 3, 4, 5, 5]
# unique = []
# for i in l: 
#     if i not in unique:
#         unique.append(i)
# print(unique)
    
# l = [10, 5, 25, 8, 20]
# largest = float('-inf')
# second_largest = float('-inf')
# for num in l:
#     if num > largest:
#         second_largest = largest
#         largest = num
#     elif num > second_largest and num != largest:
#         second_largest = num
# print("Second largest : ", second_largest)

# l = [1, 2, 3, 4, 5]
# even = []
# odd = []
# for i in l:
#     if i % 2 == 0:
#         even.append(i)
#     else:
#         odd.append(i)
# print(even)
# print(odd)

# l = list(map(int, input("enter number separated by space : ").split()))
# count = 0
# total = 0
# maximum = float('-inf')
# minimum = float('inf')
# for num in l:
#     count += 1
#     total += num
#     if num > maximum:
#         maximum = num
#     if num < minimum:
#         minimum = num
# average = total / count

# print("Total : ", count)
# print("Sum : ", total)
# print("Average : ", average)
# print("Maximum : ", maximum)
# print("Minimum : ", minimum)


