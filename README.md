# TeamFlow: Employee and Task Management Foundation

**Milestone 1** of a Python object-oriented programming project.

TeamFlow is a small command-line program that models a company's employees and the tasks assigned to them. It uses several related classes to store employee details, assign tasks to people and show who is responsible for what.

## Learning objectives

This milestone shows that I can:

1. Design multiple related Python classes
2. Apply inheritance
3. Use constructors and `super()`
4. Apply encapsulation
5. Create and call class methods
6. Manage multiple objects using lists
7. Connect different classes together

## Project structure

```
TeamFlow/
│
├── management_foundation.py   # All classes and the company simulation
└── README.md
```

## How it works

### Employees

| Class | Inherits from | Extra attribute | Own behaviour |
|---|---|---|---|
| `Employee` | none | none | Stores employee ID, full name, department and job role. `display_details()` prints them. |
| `Developer` | `Employee` | `programming_language` | `display_details()` prints the inherited details, then the language. |
| `ProjectManager` | `Employee` | `projects_managed` | `display_details()` prints the inherited details, then the manager information. |

`Developer` and `ProjectManager` call `super().__init__()` to set up the attributes they inherit, and use `super().display_details()` to reuse the parent's output.

### Tasks

Each `Task` stores:

- Task ID
- Task title
- Description
- Assigned employee (an `Employee` object, so the task is connected to a person)
- Priority
- Status

**Encapsulation:** the status is stored in a private attribute (`__status`). It can only be set through `set_status()`, which accepts these values and raises a `ValueError` for anything else:

- `Pending`
- `In Progress`
- `Completed`

Priority is also validated by `set_priority()`, which accepts `Low`, `Medium`, `High` and `Urgent`.

### Working with tasks

- **Create a task:** make a new `Task` object with its ID, title, description, assigned employee, priority and status.
- **Assign a task:** each task is given its employee when it is created, so the task is linked to that person.
- **Change a task's status:** call `set_status()` on the task with one of the three valid statuses.
- **Display a task:** call `display_details()`, which prints the task and the full name of the employee responsible.
- **Display tasks for one employee:** `display_employee_tasks(employee, tasks)` loops through a list of tasks and prints only those assigned to that employee.

### Company simulation

The program creates:

- 1 project manager
- 6 developers
- 6 tasks, each assigned to a different developer, with different priorities and statuses

The tasks are kept in a list (`all_tasks`) and the program prints the details of every employee and task, so the report shows who is responsible for each task and its current status. It also shows the tasks belonging to particular developers.

### Input validation test

The last two lines create tasks with an invalid priority (`"Extreme"`) and an invalid status (`"Finished"`). They are there to show the validation works. The first one raises `ValueError: Invalid priority`, and the program stops at that point.

## Requirements

- Python 3.8 or newer
- No external libraries are needed

## How to run

1. Download or clone the project.
2. Open a terminal in the project folder.
3. Run:

```bash
python management_foundation.py
```

On some systems, use `python3` instead of `python`.

## Example output

```
Task_id: 7, Task_tittle: Build a farm, Description: use c++, Assigned_employee: Lizzy Awe, Priority: Urgent, Status:Pending
 ID: 9, Fullname: Seun Cole, Department: Engineering, Jobrole: Programmer
 Manager: Front End
```

## Concepts demonstrated

- **Inheritance:** `Developer` and `ProjectManager` extend `Employee`.
- **Constructors and `super()`:** child classes reuse the parent's setup and display code.
- **Encapsulation:** task status is private and changed only through a method that validates it.
- **Connected classes:** every `Task` holds a reference to an `Employee` object.
- **Lists:** tasks and employees are stored in lists and looped through or filtered.

## Author

Oluwaseun Solagbade
