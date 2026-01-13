import csv
import os
from vacations import load_vacations, vacations_list

REPORTS_DIR = "reports"

def export_vacation_report(month, year):
    load_vacations()  

    
    filtered = [
        v for v in vacations_list
        if v["status"] == "APPROVED" and int(v["month"]) == month and int(v["year"]) == year
    ]

    if not filtered:
        print(f"No approved vacation requests found for {month}/{year}.")
        return

    
    if not os.path.exists(REPORTS_DIR):
        os.makedirs(REPORTS_DIR)

    file_name = f"{REPORTS_DIR}/reporte_vacaciones_{year}_{str(month).zfill(2)}.csv"

    with open(file_name, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        
        writer.writerow([
            "employee_id",
            "employee_name",
            "start_date",
            "end_date",
            "days_calculated",
            "month",
            "year"
        ])
        
        for v in filtered:
            writer.writerow([
                v["employee_id"],
                v["employee_name"],
                v["start_date"],
                v["end_date"],
                v["days_calculated"],
                v["month"],
                v["year"]
            ])

    print(f"Report exported successfully: {file_name}")

