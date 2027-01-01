print("===== TO-DO LIST MANAGER =====")

tasks = []


def show_menu():
    print("\n1. Add Task")
    print("2. View Tasks")
    print("3. Mark Task as Completed")
    print("4. Delete Task")
    print("5. Exit")


def add_task():
    task = input("Enter your task: ").strip()

    if task:
        tasks.append({"name": task, "completed": False})
        print("Task added successfully!")
    else:
        print("Task cannot be empty!")


def view_tasks():
    if not tasks:
        print("No tasks available.")
        return

    print("\n===== YOUR TASKS =====")

    for index, task in enumerate(tasks, start=1):
        status = "Completed" if task["completed"] else "Pending"
        print(f"{index}. {task['name']} [{status}]")


def complete_task():
    view_tasks()

    if not tasks:
        return

    try:
        number = int(input("Enter task number to complete: "))

        if 1 <= number <= len(tasks):
            tasks[number - 1]["completed"] = True
            print("Task marked as completed!")
        else:
            print("Invalid task number!")

    except ValueError:
        print("Please enter a valid number!")


def delete_task():
    view_tasks()

    if not tasks:
        return

    try:
        number = int(input("Enter task number to delete: "))

        if 1 <= number <= len(tasks):
            removed_task = tasks.pop(number - 1)
            print(f"Deleted task: {removed_task['name']}")
        else:
            print("Invalid task number!")

    except ValueError:
        print("Please enter a valid number!")


while True:
    show_menu()

    choice = input("\nEnter your choice (1-5): ")

    if choice == "1":
        add_task()
    elif choice == "2":
        view_tasks()
    elif choice == "3":
        complete_task()
    elif choice == "4":
        delete_task()
    elif choice == "5":
        print("Thank you for using To-Do List Manager!")
        break
    else:
        print("Invalid choice! Please select 1-5.")