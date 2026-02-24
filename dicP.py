import json
import os

FILE_NAME = "dic.json"

# ✅ Load JSON safely (empty file handled)
def load_json():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            try:
                return json.load(file)
            except json.JSONDecodeError:
                return {}
    return {}

# Save dictionary to JSON file
def save_json(data):
    with open(FILE_NAME, "w") as file:
        json.dump(data, file, indent=4)

# Add problem solution to JSON
def add_problem(problem_name, solution):
    data = load_json()
    data[problem_name] = solution
    save_json(data)

# 1st Problem Solution
# student = {
#     'name': 'khairul',
#     'age': 22,
#     'skill': 'python'
# }

# print(student['name'])
# print(student.get('name', 'error'))

# student['age'] = 23
# print(student)

# student.update({'age': 24})
# print(student)

# student['city'] = 'Dhaka'
# print(student)

# # ✅ Add 1st problem to dic.json
# add_problem("problem_1_student", student)


# 2nd problem ----------------

# person = {'name' : 'Karim', 'age' : 35, 'job' : 'Developer'}
# keys = list(person.keys())
# print("Keys", keys)
# value = list(person.values())
# print(value)
# items = {k: v for k,v in person.items()}
# for k,v in items.items():
#     print(f"{k} : {v}")
# solution_dict = {
#     "keys" : keys,
#     "values" : value,
#     "items" : items
# }
# add_problem("Problem_2_person", solution_dict)


# 3rd problem --------------------- 

# marks = {
#     'Rahim' : 75,
#     'Karim' : 82,
#     'Hasan' : 68,
#     'Salma' : 90
# }

# for k,v in marks.items():
#     print(f"{k} : {v}")
#     if v > 80 :
#         print(f"{k} Passed with distinction")
#     elif 70 <= v <= 80:
#         print(f"Passed {k}")
#     else:
#         print(f"{k} Failed")


# students = [
#     {"name": "Rahim", "marks": 75, "status": ""},
#     {"name": "Karim", "marks": 82, "status": ""},
#     {"name": "Hasan", "marks": 68, "status": ""},
#     {"name": "Salma", "marks": 90, "status": ""},
#     {"name": "Rina", "marks": 79, "status": ""}
# ]
# for student in students:
#     marks = student['marks']
#     if marks > 80:
#         student['status'] = "Passed with distinction"
#     elif 70 <= marks <= 80:
#         student['status'] = "Passed"
#     else:
#         student["status"] = "Failed"
# for student in students:
#     print(student)


# marks = {
#     "Rahim": 75,
#     "Karim": 82,
#     "Hasan": 68,
#     "Salma": 90,
#     "Rina": 79
# }
# student = {k : v for k, v in marks.items()}
# for k, v in student.items():
#     if v >= 70:
#         student[k] = 'Passed'
#     else:
#         student[k] = 'Failed'
# for k,v in student.items():
#     print(f"{k} : {v}")


# marks_sem1 = {"Rahim": 75, "Karim": 82, "Hasan": 68}
# marks_sem2 = {"Rahim": 80, "Karim": 78, "Hasan": 72}

# average_marks = {k : (marks_sem1[k] + marks_sem2[k]) / 2 for k in marks_sem1}
# for k, v in average_marks.items():
#     print(f"{k} : {v}")


# marks_sem1 = {"Rahim": 75, "Karim": 82, "Hasan": 68}
# marks_sem2 = {"Salma": 90, "Rina": 79, "Karim": 78}
# all_student = set(marks_sem1) | set(marks_sem2)
# avg_marks = {}
# for student in all_student:
#     sem1 = marks_sem1.get(student, 0)
#     sem2 = marks_sem2.get(student, 0)
#     average = (sem1 + sem2) / 2
#     avg_marks[student] = average
# for student, avg in avg_marks.items():
#     print(f"{student} : {avg}")