# Project 16 – To-Do List Manager 📝

A simple command-line To-Do List Manager built using Python. This application helps users organize daily tasks by adding, viewing, completing, and deleting tasks.

## 🚀 Features

- Add new tasks.
- View all available tasks.
- Mark tasks as completed.
- Delete tasks.
- Display task status (Pending / Completed).
- Handle invalid inputs.
- Simple menu-driven interface.

## 🛠️ Technologies Used

- Python 3
- Built-in Python libraries only

## ⚙️ How It Works

1. The program displays a menu with five options.
2. Users can add tasks to a list.
3. Each task is stored as a dictionary containing its name and completion status.
4. Users can view all tasks and their current status.
5. Users can mark a selected task as completed.
6. Users can delete tasks using their task number.
7. The program continues running until the user selects Exit.

## ▶️ How to Run

Make sure Python 3 is installed.

```bash
python main.py
```

## 📸 Sample Output

```text
===== TO-DO LIST MANAGER =====

1. Add Task
2. View Tasks
3. Mark Task as Completed
4. Delete Task
5. Exit

Enter your choice (1-5): 1
Enter your task: Complete Python practice
Task added successfully!

Enter your choice (1-5): 2

===== YOUR TASKS =====
1. Complete Python practice [Pending]

Enter your choice (1-5): 3
Enter task number to complete: 1
Task marked as completed!

Enter your choice (1-5): 2

===== YOUR TASKS =====
1. Complete Python practice [Completed]
```

## 🧠 Python Concepts Practiced

- Lists and dictionaries
- Functions
- While and for loops
- Conditional statements
- User input handling
- Exception handling (`try-except`)
- List methods (`append`, `pop`)
- CRUD operations

## 📂 Project Structure

```text
project-16_todo_list/
│
├── main.py
├── README.md
└── screenshots/
    └── output.png
```

## 📷 Screenshot

![To-Do List Manager Output](screenshots/output.png)

## 🎯 Learning Outcomes

- Learned how to build a menu-driven Python application.
- Practiced storing and managing structured data.
- Implemented basic CRUD operations.
- Improved input validation and error handling.

---

**Author:** T Revanth

**GitHub:** [trevanth120-collab](https://github.com/trevanth120-collab)