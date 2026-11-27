students = {
    "Hermione" : "Griffindor",
    "Harry" : "Griffindor",
    "Ron" : "Griffindor",
    "Draco" : "Slytherin",
}
for student in students:
    print(student, students[student], sep=", ")

print("Dictionary within a list")

studentsF = [
    {"name" : "Hermione", "house" : "Griffindor", "patronous" : "Otter"},
    {"name" : "Harry", "house" : "Griffindor", "patronous" : "Stag"},
    {"name" : "Ron", "house" : "Griffindor", "patronous" : "Jack Russel terrier"},
    {"name" : "Draco", "house" : "Slytherin", "patronous" : None}

]
for student in studentsF:
    print(student["name"], student["house"] , student["patronous"], sep=", ")