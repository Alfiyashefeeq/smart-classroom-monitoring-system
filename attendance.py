from openpyxl import Workbook, load_workbook
from datetime import datetime
import os

def mark_attendance(name):

    filename = "attendance.xlsx"

    today = datetime.now().strftime("%Y-%m-%d")
    current_time = datetime.now().strftime("%H:%M:%S")

    if not os.path.exists(filename):

        workbook = Workbook()
        sheet = workbook.active

        sheet.append([
            "Name",
            "Date",
            "Time",
            "Status"
        ])

        workbook.save(filename)

    workbook = load_workbook(filename)
    sheet = workbook.active

    already_marked = False

    for row in sheet.iter_rows(min_row=2, values_only=True):

        if row[0] == name and row[1] == today:
            already_marked = True
            break

    if not already_marked:

        sheet.append([
            name,
            today,
            current_time,
            "Present"
        ])

        workbook.save(filename)

        print(f"{name} attendance marked")

    else:
        print(f"{name} already marked today")