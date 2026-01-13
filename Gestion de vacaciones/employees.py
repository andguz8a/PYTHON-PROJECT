import csv
import os

EMPLOYEES_FILE = "data/employees.csv"
employees_list = []


def initialize_employees_file():
    if not os.path.exists(EMPLOYEES_FILE):
        with open(EMPLOYEES_FILE, mode="w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow([
                "employee_id",
                "full_name",
                "role",
                "department",
                "contract_start_date"
            ])


def load_employees():
    employees_list.clear()
    if os.path.exists(EMPLOYEES_FILE):
        with open(EMPLOYEES_FILE, mode="r", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                employees_list.append(row)


def rewrite_employees_csv():
    with open(EMPLOYEES_FILE, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow([
            "employee_id",
            "full_name",
            "role",
            "department",
            "contract_start_date"
        ])
        for e in employees_list:
            writer.writerow([
                e["employee_id"],
                e["full_name"],
                e["role"],
                e["department"],
                e["contract_start_date"]
            ])


def add_employee(full_name, role, department, contract_start_date):
    new_id = str(len(employees_list) + 1).zfill(4)
    new_employee = {
        "employee_id": new_id,
        "full_name": full_name,
        "role": role,
        "department": department,
        "contract_start_date": contract_start_date
    }
    employees_list.append(new_employee)
    rewrite_employees_csv()
    print(f"Employee {full_name} added successfully with ID {new_id}.")


def remove_employee(employee_id):
    for e in employees_list:
        if e["employee_id"] == employee_id:
            employees_list.remove(e)
            rewrite_employees_csv()
            return True, f"Employee {employee_id} removed successfully."
    return False, "Employee ID not found."


def update_employee(employee_id):
    employee = None
    for e in employees_list:
        if e["employee_id"] == employee_id:
            employee = e
            break

    if employee is None:
        print("Employee ID not found.")
        return

    print(f"Updating employee {employee['full_name']} (ID {employee_id})")
    full_name = input(f"Enter new full name [{employee['full_name']}]: ").strip() or employee['full_name']
    role = input(f"Enter new role [{employee['role']}]: ").strip() or employee['role']
    department = input(f"Enter new department [{employee['department']}]: ").strip() or employee['department']
    contract_start_date = input(f"Enter new contract start date [{employee['contract_start_date']}]: ").strip() or employee['contract_start_date']

    employee['full_name'] = full_name
    employee['role'] = role
    employee['department'] = department
    employee['contract_start_date'] = contract_start_date

    rewrite_employees_csv()
    print(f"Employee {employee_id} updated successfully.")


def view_employees():
    print("\n--- Employees List ---")
    load_employees()
    if not employees_list:
        print("No employees registered.")
        return
    for e in employees_list:
        print(
            f"ID: {e['employee_id']} | Name: {e['full_name']} | Role: {e['role']} | "
            f"Department: {e['department']} | Contract Start: {e['contract_start_date']}"
        )


def get_employee_by_id(employee_id):
    for e in employees_list:
        if e["employee_id"] == employee_id:
            return e
    return None

