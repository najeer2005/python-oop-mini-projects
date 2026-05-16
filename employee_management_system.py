class Employee:
    def __init__(self,name,emp_id,designation,salary):
        self.name=name
        self.emp_id=emp_id
        self.designation=designation
        self.salary=salary
    def update_designation(self,new_designation):
        self.designation=new_designation
        print(f"designation updated to {self.designation}")
    def annual_salary(self):
        annual_salary=self.salary * 12
        return annual_salary
    def display_employee_details(self):
        print(f"name={self.name}")
        print(f"employee_id={self.emp_id}")
        print(f"designation={self.designation}")
        print(f"annual_salary={self.annual_salary()}")
employee=Employee('najeer',"E144","junior software engineer",60000)
employee.display_employee_details()
employee.update_designation("senior software developer")
employee.display_employee_details()
employee.annual_salary()
        