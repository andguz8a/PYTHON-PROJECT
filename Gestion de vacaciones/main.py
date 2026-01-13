from users import validate_user
from employees import (
    initialize_employees_file,
    load_employees,
    add_employee,
    remove_employee,
    update_employee,
    view_employees
)
from validators import (
    validate_employee_name,
    validate_role,
    validate_department,
    validate_contract_date,
    validate_employee_id
)
from vacations import (
    initialize_vacations_file,
    load_vacations,
    view_employee_vacations,
    request_vacation,
    approve_reject_vacation,
    admin_reports,
    get_all_vacations
)


initialize_employees_file()
initialize_vacations_file()
load_employees()
load_vacations()

def login():
    while True:
        username = input("Enter your username: ").strip()
        password = input("Enter your password: ").strip()
        if username == "" or password == "":
            print("Username and password cannot be empty.")
            continue
        if len(username) > 20:
            print("Username cannot exceed 20 characters.")
            continue
        if not password.isdigit() or len(password) != 4:
            print("Password must be a 4-digit number.")
            continue
        user = validate_user(username, password)
        if user is None:
            print("Invalid username or password.")
            continue
        print(f"Welcome, {user['username']}!")
        return user

def menu_admin():
    print("\nAdmin Menu:")
    print("1. Employee Management")
    print("2. View All Vacation Requests")
    print("3. Approve/Reject vacations")
    print("4. Reports")
    print("5. Logout")

def menu_employee():
    print("\nEmployee Menu:")
    print("1. Request vacations")
    print("2. View vacation status")
    print("3. Logout")

def menu_employee_management():
    print("\nEmployee Management Menu:")
    print("1. Add Employee")
    print("2. Remove Employee")
    print("3. Update Employee")
    print("4. View Employees")
    print("5. Back to Main Menu")

def main():
    user = login()
    while True:
        if user['role'] == 'admin':
            menu_admin()
            valid_options = ['1','2','3','4','5']
        else:
            menu_employee()
            valid_options = ['1','2','3']
        option = input(f"Select an option ({'-'.join(valid_options)}): ").strip()
        if option not in valid_options:
            print("Invalid option.")
            continue

        if user['role'] == 'admin':
            if option == '1':  
                while True:
                    menu_employee_management()
                    option_ems = input("Select an option (1-5): ").strip()
                    if option_ems not in ['1','2','3','4','5']:
                        print("Invalid option.")
                        continue
                    if option_ems == '1': 
                        while True:
                            name_employee = input("Enter employee full name: ").strip()
                            valid, msg = validate_employee_name(name_employee)
                            if valid: break
                            print(msg)
                        while True:
                            role_employee = input("Enter role (admin/employee): ").strip().lower()
                            valid, msg = validate_role(role_employee)
                            if valid: break
                            print(msg)
                        while True:
                            department_employee = input("Enter department: ").strip()
                            valid, msg = validate_department(department_employee)
                            if valid: break
                            print(msg)
                        while True:
                            contract_start_date = input("Enter start date (YYYY-MM-DD): ").strip()
                            valid, msg = validate_contract_date(contract_start_date)
                            if valid: break
                            print(msg)
                        add_employee(name_employee, role_employee, department_employee, contract_start_date)
                    elif option_ems == '2':  
                        emp_id_input = input("Enter employee ID to remove: ").strip()
                        valid, result = validate_employee_id(emp_id_input)
                        if not valid:
                            print(result)
                            continue
                        emp_id = result
                        success, message = remove_employee(emp_id)
                        print(message)
                    elif option_ems == '3':  
                        emp_id = input("Enter Employee ID to update: ").strip()
                        update_employee(emp_id)
                    elif option_ems == '4':  
                        view_employees()
                    elif option_ems == '5':  
                        break
            elif option == '2':  
                all_vacations = get_all_vacations()
                if not all_vacations:
                    print("No vacation requests.")
                else:
                    for v in all_vacations:
                        print(
                            f"ID: {v['vacation_id']} | Employee: {v['employee_name']} | "
                            f"Start: {v['start_date']} | End: {v['end_date']} | Status: {v['status']}"
                        )
            elif option == '3':
                approve_reject_vacation()
            elif option == '4':
                admin_reports()
            elif option == '5':
                print("Logging out...")
                break
        else:  
            if option == '1':
                
                from employees import get_employee_by_id
                employee = get_employee_by_id(user['employee_id'])
                request_vacation(user['employee_id'], employee['full_name'], employee['contract_start_date'])
            elif option == '2':
                view_employee_vacations(user['employee_id'])
            elif option == '3':
                print("Logging out...")
                break

if __name__ == "__main__":
    main()



