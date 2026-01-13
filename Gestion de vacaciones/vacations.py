import csv
import os
from datetime import datetime, timedelta
from validators import validate_date_format, validate_vacation_id

VACATIONS_FILE = "data/vacations.csv"
vacations_list = []

def initialize_vacations_file():
    if not os.path.exists(VACATIONS_FILE):
        with open(VACATIONS_FILE, mode="w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow([
                "vacation_id",
                "employee_id",
                "employee_name",
                "start_date",
                "end_date",
                "days_calculated",
                "status",
                "month",
                "year"
            ])

def load_vacations():
    vacations_list.clear()
    if os.path.exists(VACATIONS_FILE):
        with open(VACATIONS_FILE, mode="r", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                vacations_list.append(row)

def rewrite_vacations_csv():
    with open(VACATIONS_FILE, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow([
            "vacation_id",
            "employee_id",
            "employee_name",
            "start_date",
            "end_date",
            "days_calculated",
            "status",
            "month",
            "year"
        ])
        for v in vacations_list:
            writer.writerow([
                v["vacation_id"],
                v["employee_id"],
                v["employee_name"],
                v["start_date"],
                v["end_date"],
                v["days_calculated"],
                v["status"],
                v["month"],
                v["year"]
            ])

def months_worked(contract_start_date):
    start = datetime.strptime(contract_start_date, "%Y-%m-%d")
    today = datetime.today()
    months = (today.year - start.year) * 12 + (today.month - start.month)
    if today.day < start.day:
        months -= 1
    return max(months, 0)

def calculate_vacation_days(start_date, end_date):
    start = datetime.strptime(start_date, "%Y-%m-%d")
    end = datetime.strptime(end_date, "%Y-%m-%d")
    delta = (end - start).days + 1
    days_count = 0
    for i in range(delta):
        day = start + timedelta(days=i)
        if day.weekday() != 6:  # Ignorar domingos
            days_count += 1
    return days_count

def request_vacation(employee_id, employee_name, contract_start_date):
    print("\n--- Request Vacation ---")
    if months_worked(contract_start_date) < 6:
        print("You must have at least 6 months of work to request vacation.")
        return

    while True:
        start_date = input("Enter start date (YYYY-MM-DD): ").strip()
        valid, msg = validate_date_format(start_date)
        if valid:
            break
        print(msg)

    while True:
        end_date = input("Enter end date (YYYY-MM-DD): ").strip()
        valid, msg = validate_date_format(end_date)
        if valid:
            break
        print(msg)

    days_requested = calculate_vacation_days(start_date, end_date)
    new_id = str(len(vacations_list) + 1).zfill(4)
    month = datetime.strptime(start_date, "%Y-%m-%d").month
    year = datetime.strptime(start_date, "%Y-%m-%d").year

    new_vacation = {
        "vacation_id": new_id,
        "employee_id": employee_id,
        "employee_name": employee_name,
        "start_date": start_date,
        "end_date": end_date,
        "days_calculated": days_requested,
        "status": "PENDING",
        "month": month,
        "year": year
    }

    vacations_list.append(new_vacation)
    rewrite_vacations_csv()
    print(f"\nVacation request submitted successfully with ID {new_id} ({days_requested} days).")

def view_employee_vacations(employee_id):
    print("\n--- Your Vacation Requests ---")
    load_vacations()
    found = False
    for v in vacations_list:
        if v["employee_id"] == employee_id:
            found = True
            print(
                f"ID: {v['vacation_id']} | "
                f"Start: {v['start_date']} | "
                f"End: {v['end_date']} | "
                f"Days: {v['days_calculated']} | "
                f"Status: {v['status']}"
            )
    if not found:
        print("You have no vacation requests yet.")

def get_all_vacations():
    load_vacations()
    return vacations_list

def approve_reject_vacation():
    print("\n--- Approve or Reject Vacation Request ---")
    load_vacations()
    if not vacations_list:
        print("No vacation requests.")
        return

    for v in vacations_list:
        print(
            f"ID: {v['vacation_id']} | Employee: {v['employee_name']} | "
            f"Start: {v['start_date']} | End: {v['end_date']} | Status: {v['status']}"
        )

    vacation_id = input("Enter vacation ID to process: ").strip()
    valid, result = validate_vacation_id(vacation_id)
    if not valid:
        print(result)
        return

    selected = None
    for v in vacations_list:
        if v["vacation_id"] == vacation_id:
            selected = v
            break
    if selected is None:
        print("Vacation ID not found.")
        return

    decision = input("Approve (A) / Reject (R): ").strip().upper()
    if decision not in ["A", "R"]:
        print("Invalid option.")
        return
    selected["status"] = "APPROVED" if decision == "A" else "REJECTED"
    rewrite_vacations_csv()
    print(f"Vacation request {vacation_id} updated successfully.")

def admin_reports():
    print("\n--- Reports ---")
    load_vacations()
    total_requests = len(vacations_list)
    approved = sum(1 for v in vacations_list if v["status"] == "APPROVED")
    rejected = sum(1 for v in vacations_list if v["status"] == "REJECTED")
    pending = sum(1 for v in vacations_list if v["status"] == "PENDING")
    print(f"Total vacation requests: {total_requests}")
    print(f"Approved: {approved}")
    print(f"Rejected: {rejected}")
    print(f"Pending: {pending}")


