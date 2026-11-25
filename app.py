
def add_employee(name, employee_id):
    return {
        "name": name,
        "employee_id": employee_id
    }

def get_employee_details(employee):
    return f"Employee: {employee['name']}, ID: {employee['employee_id']}"

if __name__ == "__main__":
    employee = add_employee("Jahnavi", 101)
    print(get_employee_details(employee))
