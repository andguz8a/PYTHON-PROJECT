from datetime import datetime


def validate_employee_name(name):
    if len(name) == 0:
        return False, "Employee name cannot be empty."
    if len(name) > 50:
        return False, "Employee name cannot exceed 50 characters."
    return True, ""


def validate_role(role):
    if role not in ["admin", "employee"]:
        return False, "Role must be 'admin' or 'employee'."
    return True, ""


def validate_department(department):
    if len(department) == 0:
        return False, "Department cannot be empty."
    if len(department) > 50:
        return False, "Department cannot exceed 50 characters."
    return True, ""


def validate_contract_date(date_str):
    try:
        datetime.strptime(date_str, "%Y-%m-%d")
        return True, ""
    except ValueError:
        return False, "Date must be in format YYYY-MM-DD."

def validate_date_format(date_str):
    """Usado en vacaciones y contratos"""
    try:
        datetime.strptime(date_str, "%Y-%m-%d")
        return True, ""
    except ValueError:
        return False, "Date must be in format YYYY-MM-DD."


def validate_employee_id(id_str):
    if not id_str.isdigit():
        return False, "Employee ID must be a number."
    return True, id_str.zfill(4)


def validate_vacation_id(id_str):
    if not id_str.isdigit():
        return False, "Vacation ID must be a number."
    return True, id_str.zfill(4)
