
# d = {
#     'name' : 'python',
#     'fees' : 8000,
#     'duration' : '2 month'
# }
# print(d)
# f = d['fees']
# print(f)
# for n in d:
#     print(n, ":", d[n])

# d = {
#     'name' : 'khairul',
#     'cgpa' : 1.00,
#     'semester' : 4
# }
# c = d.get('semester')
# print(c)
# for a in d.keys():
#     print(a)
# for i in d.values():
#     print(i)
# for a,b in d.items():
#     print(a,b)
# del d['cgpa']
# print(d)

# d = dict(name = 'python', fees = 800)
# d.update({'fees' : 100})
# d['student'] = 'khairul'
# print(d)

# course = {
#     'php' : {'duration' : '3 Month', 'fees': 1500},
#     'java' : {'duration' : '4 Month', 'fees' : 800}
# }
# course['java']['fees'] = 900
# print(course)
# print(course['java']['fees'])
# for k,v in course.items():
#     print(k,v)
# for k,v in course.items():
#     print(k, v['duration'], v['fees'])