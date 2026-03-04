#########################################################################################################
'''
Create an employee hierarchy to calculate total salaries with different bonus structures:

1) Employee (base class) — stores name and base_salary. The total_salary() method returns the base salary.

2) Manager — adds bonus_percent. Overrides total_salary() to return base_salary * (1 + bouns_percent/100)

3) Developer — adds completed_projects. Overrides total_salary() to return base_salary + completed_projects * 500

4) Intern — no bonus. The total_salary() method returns just the base salary.

Given an employee’s information, create the appropriate object and output their details.

Input format
A single line containing employee information:

For Manager: Manager name base_salary bonus_percent

For Developer: Developer name base_salary completed_projects

For Intern: Intern name base_salary

All numerical values are integers.

Output format
A single line in the format: Name: [name], Total: [total_salary]

The total salary should be formatted to 2 decimal places.

Examples:

Input
Manager Alice 5000 10
Output
Name: Alice, Total: 5500.00

Input
Developer Bob 4000 3
Output
Name: Bob, Total: 5500.00
 

'''
#########################################################################################################

class Employee:
    def __init__(self, name: str, base_salary: int):
        self.name = name
        self.base_salary = base_salary
    def total_salary(self):
        return self.base_salary
    
class Manager(Employee):
    def __init__(self, name: str, base_salary: int, bonus_percent: int):
        super().__init__(name, base_salary)
        self.bonus_percent = bonus_percent
        
    def total_salary(self):
        return (self.base_salary * (1 + self.bonus_percent / 100) ) 
    
class Developer(Employee):
    def __init__(self, name: str, base_salary: int, completed_projects: int):
        super().__init__(name, base_salary)
        self.completed_projects = completed_projects
        
    def total_salary(self):
        return ( self.base_salary + (self.completed_projects * 500) )
    
class Intern(Employee):
    def __init__(self, name: str, base_salary: int):
        super().__init__(name, base_salary)
        
    def total_salary(self):
        return super().total_salary()
    
employee_data = input().split()
role = employee_data[0]

emp = None

match role:
    case "Manager":
        emp = Manager(employee_data[1], int(employee_data[2]), int(employee_data[3])) # name, base_salary, bonus_percent
    case "Developer":
        emp = Developer(employee_data[1], int(employee_data[2]), int(employee_data[3])) # name, base_salary, completed_projects
    case "Intern":
        emp = Intern(employee_data[1], int(employee_data[2])) # name, base_salary
        
if emp:
    print(f"Name: {emp.name}, Total: {emp.total_salary():.2f}") 