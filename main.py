studentStephen = {
    "name": "Stephen Easley-Walsh",
    "year": 1984,
    "paid": True,
    "subjects": ["AES", "Maths", "Programming", "Physics"]
}

studentJack = {
    "name": "Jack Pumpkin",
    "year": 1990,
    "paid": False,
    "subjects": ["AES", "Maths", "Programming", "Chemistry"]
}

studentJill = {
    "name": "Jill Pumpkin",
    "year": 1990,
    "paid": False,
    "subjects": ["AES", "Maths", "Programming", "Chemistry"]
}

students = [studentStephen, studentJack, studentJill]

for student in students:
    if student["paid"] == False:
        print(student["name"], "has not paid!")