class Employee:
    def __init__(self, Employee_id, Full_name, Department, Job_role):
        self.Employee_id = Employee_id
        self.Full_name = Full_name
        self.Department = Department
        self.Job_role = Job_role
        
    def display_details(self):
        print(f" ID: {self.Employee_id}, Fullname: {self.Full_name}, Department: {self.Department}, Jobrole: {self.Job_role}")

class Developer(Employee):
    def __init__(self, Employee_id, Full_name, Department, Job_role, programming_language):
        super().__init__(Employee_id, Full_name, Department, Job_role)
        self.programming_language = programming_language
        
    def display_details(self):
        super().display_details()
        print(f"Language: {self.programming_language}")
        

class ProjectManager(Employee):
    def __init__(self, Employee_id, Full_name, Department, Job_role, projects_managed):
        super().__init__(Employee_id, Full_name, Department, Job_role)
        self.projects_managed = projects_managed
    
    def display_details(self):
        super().display_details()
        print(f" Manager: {self.projects_managed}")
        
class Task():
    def __init__(self, Task_id, Task_title, description, assigned_employee, priority, status):
            self.Task_id = Task_id
            self.Task_title = Task_title
            self.description = description
            self.assigned_employee = assigned_employee
            
            self.set_priority(priority)
            self.set_status(status)
    
    def set_priority(self, priority):
        Valid_priority = ["Low", "Medium", "High", "Urgent"]
        if priority in Valid_priority:
            self.priority = priority
        
        else:
            raise ValueError("Invalid priority")
            
    def set_status(self, status):
        valid_status = ["Pending", "In Progress", "Completed"]
        if status in valid_status:
            self.__status = status
        else:
            raise ValueError("Invalid status")
     
    def display_details(self):
        print(f"Task_id: {self.Task_id}, Task_tittle: {self.Task_title}, Description: {self.description}, Assigned_employee: {self.assigned_employee.Full_name}, Priority: {self.priority}, Status:{self.__status}")
    
def display_employee_tasks(employee, tasks):
    for task in tasks:
        if task.assigned_employee == employee:
            task.display_details()


Employee2 = ProjectManager(9, "Seun Cole","Engineering", "Programmer", "Front End")
Developer1 = Developer(1, "Sam Don", "Admin", "Welfare", "Python")
Developer2 = Developer(2, "Dan Dan", "Banking", "Finance", "Java")
Developer3 = Developer(3, "Prosper ori", "Soccer", "Football", "Go")
Developer4 = Developer(4, "Bello Moo", "Cooking", "Rice", "Rust")
Developer5 = Developer(5, "Bisi Alo", "Aircraft", "Pilot", "Typescript")
Developer6 = Developer(6, "Lizzy Awe", "Doctor", "Treat patient", "Nodes")

Task1 = Task(1, "Build channel", "create video", Developer1, "High", "Completed")
Task2 = Task(2, "construct school", "Architect drawing", Developer2, "Low", "In Progress")
Task3 = Task(3, "Build Game", "play with console", Developer3, "Medium", "Pending")
Task4 = Task(4, "Build Landing page", "use html", Developer4, "Urgent", "Completed") 
Task5 = Task(5, "Draw A chart", "use java", Developer5, "Medium", "Pending")   
Task7 = Task(7, "Build a farm", "use c++", Developer6, "Urgent", "Pending")   


Task7.display_details()
Employee2.display_details()
Developer1.display_details()
Developer2.display_details()
Developer3.display_details()
Task1.display_details()
Task2.display_details()
Task3.display_details()
Task4.display_details()
Task5.display_details()
 

for Employee in [Employee2]:
    Employee.display_details()

for Developer in [Developer1, Developer2, Developer3, Developer4, Developer5, Developer6]:
    Developer.display_details()

all_tasks = [Task1, Task2, Task3, Task4, Task5, Task7]

display_employee_tasks(Developer1, all_tasks)
display_employee_tasks(Developer6, all_tasks)

Task8 = Task(8, "Test task", "Testing priority", Developer1, "Extreme", "Pending")
Task9 = Task(9, "Test task", "Testing status", Developer1, "High", "Finished")