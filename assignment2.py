student_names = ["Joe", "Chris", "Charles", "Ben", "Gift", "Anthony"]

print("List of Student Names:")
for name in student_names:
    print(name)



#  creat a tuple of five student name 
students = ("Alice", "Chris", "Joe", "Charles", "Ben")

# print the first value (first name)
print("first name:", students[1])

# print the last value (last name)
print("last name:", students[0])



students = {
    "student1": {
        "name": "chris James",
        "age": 15,
        "grade": "A"
    },
    "student2": {
        "name": "James",
        "age": 20,
        "grade": "B+"
    },
    "student3": {
        "name": "Joe",
        "age": 25,
        "grade": "A-"
    }
}
print(students["student1"]),
print(students["student2"]),
print(students["student3"])