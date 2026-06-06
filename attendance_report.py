from openpyxl import load_workbook

TOTAL_CLASSES = 30

wb = load_workbook("attendance.xlsx")
sheet = wb.active

students = {}

for row in sheet.iter_rows(min_row=2, values_only=True):

    name = row[0]

    students[name] = students.get(name, 0) + 1

print("\nATTENDANCE REPORT")
print("-" * 40)

for name, present in students.items():

    percentage = (present / TOTAL_CLASSES) * 100

    print(
        f"{name} | Present: {present} | Percentage: {percentage:.2f}%"
    )