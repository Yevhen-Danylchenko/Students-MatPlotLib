from StudentActivity import StudentActivity

students = []

students.append(StudentActivity(
    name="Anna Kovalenko",
    listOfGrades=[
        [90, 85, 88], [92, 87, 90], [85, 80, 83], [88, 86, 89],
        [91, 93, 90], [87, 85, 88], [89, 90, 92], [90, 88, 91],
        [86, 84, 85], [88, 89, 90], [92, 91, 93], [90, 89, 88]
    ],
    listOfMonthlyAtendance=[22, 21, 20, 23, 22, 21, 20, 22, 23, 21, 22, 20],
    dictActivity={"Math Club": 3, "Art Workshop": 2}
))

students.append(StudentActivity(
    name="Dmytro Shevchenko",
    listOfGrades=[
        [75, 80, 78], [82, 85, 83], [79, 77, 80], [81, 84, 82],
        [85, 88, 86], [80, 82, 81], [83, 85, 84], [86, 87, 85],
        [78, 80, 79], [82, 83, 81], [85, 86, 84], [83, 82, 81]
    ],
    listOfMonthlyAtendance=[20, 19, 18, 21, 20, 19, 18, 20, 21, 19, 20, 18],
    dictActivity={"Debate Team": 4, "Volunteering": 1}
))

students.append(StudentActivity(
    name="Olena Bondar",
    listOfGrades=[
        [95, 92, 94], [96, 93, 95], [94, 91, 92], [93, 90, 91],
        [92, 89, 90], [91, 88, 89], [90, 87, 88], [89, 86, 87],
        [88, 85, 86], [87, 84, 85], [86, 83, 84], [85, 82, 83]
    ],
    listOfMonthlyAtendance=[25, 24, 23, 25, 24, 23, 22, 24, 25, 23, 24, 22],
    dictActivity={"Chess Club": 2, "Art Workshop": 3}
))

students.append(StudentActivity(
    name="Yurii Melnyk",
    listOfGrades=[
        [70, 72, 75], [73, 75, 78], [76, 78, 80], [79, 81, 83],
        [82, 84, 86], [85, 87, 89], [88, 90, 92], [91, 93, 95],
        [94, 96, 98], [97, 99, 100], [100, 98, 96], [95, 93, 91]
    ],
    listOfMonthlyAtendance=[18, 17, 16, 19, 18, 17, 16, 18, 19, 17, 18, 16],
    dictActivity={"Math Club": 1, "Debate Team": 2}
))

students.append(StudentActivity(
    name="Kateryna Tkachenko",
    listOfGrades=[
        [88, 85, 87], [89, 86, 88], [90, 87, 89], [91, 88, 90],
        [92, 89, 91], [93, 90, 92], [94, 91, 93], [95, 92, 94],
        [96, 93, 95], [97, 94, 96], [98, 95, 97], [99, 96, 98]
    ],
    listOfMonthlyAtendance=[23, 22, 21, 24, 23, 22, 21, 23, 24, 22, 23, 21],
    dictActivity={"Volunteering": 2, "Chess Club": 3}
))

students[0].plot_combined_chart()
print(students[0].calculate_bonus_points(3))

students[1].plot_combined_chart()
print(students[1].calculate_bonus_points(3))

students[2].plot_combined_chart()
print(students[2].calculate_bonus_points(3))

students[3].plot_combined_chart()
print(students[3].calculate_bonus_points(3))

students[4].plot_combined_chart()
print(students[4].calculate_bonus_points(3))