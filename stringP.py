

# n = input("enter string : ")
# for i in range(len(n)):
#     print(n[i])

# n = input("enter string : ")
# total = 0
# for i in n:
#     total += 1
# print(total)

# n = input("enter string : ")
# vowel = 'aeiouAEIOU'
# count = 0
# for ch in n:
#     if ch in vowel:
#         count += 1
# print("Total vowel : ", count)

# n = input("enter string : ")
# result = ""
# for ch in n:
#     if 'a' <= ch <= 'z':
#         result += chr(ord(ch) - 32)
#     else:
#         result += ch
# print("Uppercase string : ", result)

# s = input("enter string : ")
# rev = ""
# for ch in s:
#     rev = ch + rev
# print(rev)

# s = input("enter string : ")
# if s == s[::-1]:
#     print("Palindrome")
# else :
#     print("Not palindrome")

# s = input("enter string : ")
# rev = ""
# for ch in s:
#     rev = ch + rev
# if s == rev:
#     print("Palindrome")
# else :
#     print("Not palindrome")


# s = input("enter string : ")
# freq = {}
# for ch in s :
#     if ch in freq:
#         freq[ch] += 1
#     else :
#         freq[ch] = 1
# print(freq)

# n = input("enter string : ")
# for ch in n :
#     if ch.isdigit():
#         print(ch, end="")

# s = input("enter string : ")
# result = ""
# new_word  = True
# for ch in s:
#     if ch == " ":
#         result += ch
#         new_word = True
#     else :
#         if new_word and 'a' <= ch <= 'z':
#             result += chr(ord(ch) - 32)
#         else:
#             result += ch
#         new_word = False
# print(result)

# s = input("enter string : ")
# result = ""
# seen = ""
# for ch in s:
#     if ch not in seen:
#         result += ch
#         seen += ch
# print(result)

# s = input("enter string : ")
# vowel = 'aeiouAEIOU'
# result = ""
# for ch in s:
#     if ch in vowel:
#         result += '*'
#     else:
#         result += ch
# print(result)