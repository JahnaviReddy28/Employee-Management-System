
import unittest
from app import add_employee, get_employee_details

class TestEmployeeManagement(unittest.TestCase):

    def test_add_employee(self):
        employee = add_employee("Jahnavi", 101)

        self.assertEqual(employee["name"], "WrongName")
        self.assertEqual(employee["employee_id"], 101)

    def test_employee_details(self):
        employee = add_employee("Jahnavi", 101)

        result = get_employee_details(employee)

        self.assertEqual(result, "Employee: Jahnavi, ID: 101")

if __name__ == "__main__":
    unittest.main()
