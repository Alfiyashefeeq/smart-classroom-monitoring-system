import tkinter as tk
from openpyxl import load_workbook

TOTAL_CLASSES = 30

wb = load_workbook("attendance.xlsx")
sheet = wb.active

students = {}

for row in sheet.iter_rows(min_row=2, values_only=True):

    name = row[0]

    students[name] = students.get(name, 0) + 1

root = tk.Tk()
root.title("Attendance Dashboard")
root.geometry("500x300")

title = tk.Label(
    root,
    text="ATTENDANCE DASHBOARD",
    font=("Arial", 16, "bold")
)
title.pack(pady=10)

for name, present in students.items():

    percentage = (present / TOTAL_CLASSES) * 100

    text = (
        f"Name: {name}\n"
        f"Present Days: {present}\n"
        f"Percentage: {percentage:.2f}%\n"
    )

    label = tk.Label(
        root,
        text=text,
        font=("Arial", 12),
        justify="left"
    )

    label.pack(pady=10)

root.mainloop()