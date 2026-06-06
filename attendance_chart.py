from openpyxl import load_workbook
import matplotlib.pyplot as plt

TOTAL_CLASSES = 30

wb = load_workbook("attendance.xlsx")
sheet = wb.active

students = {}

for row in sheet.iter_rows(min_row=2, values_only=True):

    name = row[0]

    students[name] = students.get(name, 0) + 1

names = []
percentages = []

for name, present in students.items():

    percentage = (present / TOTAL_CLASSES) * 100

    names.append(name)
    percentages.append(percentage)

plt.figure(figsize=(6, 4))
plt.bar(names, percentages)

plt.title("Attendance Percentage")
plt.xlabel("Students")
plt.ylabel("Percentage")

plt.ylim(0, 100)

plt.show()