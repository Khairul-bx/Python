
# s = {10, 20, 30, 40}
# print(s)
# for a in s:
#     print(a)

# l = [10, 20, 30, 40]
# s = set(l)
# print(s)


l = [10, 20, 30]
s = {10, 20, 30, 40}
s.remove(30)
print(s)
s.discard(10)
print(s)
s.pop()
print(s)
s.clear()
print(s)
s.add(10)
print(s)
s.update(l)
print(s)