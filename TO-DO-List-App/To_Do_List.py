import json

# Define global variables
todo_list = []

# Function to add tasks to the to-do list
def add_task():
    
    task = input("Enter the task: ")
    todo_list.append({"task": task, "completed": False})
    print("Task added")
    while True:
        task priority = input ("enter task priority()")

# Function to mark tasks as completed
def complete_task():
    view_tasks()
    task_index = int(input("Enter the index of the task to mark as completed: "))
    if task_index >= 0 and task_index < len(todo_list):
        todo_list[task_index]["completed"] = True
        print("Task marked as completed!")
    else:
        print("Invalid task index.")

# Function to view the list of tasks
def view_tasks():
    if len(todo_list) == 0:
        print("No tasks in the to-do list.")
    else:
        for index, task in enumerate(todo_list):
            status = "Completed" if task["completed"] else "Not Completed"
            print(f"{index}. {task['task']} - {status}")

# Function to delete tasks
def delete_task():
    view_tasks()
    task_index = int(input("Enter the index of the task to delete: "))
    if task_index >= 0 and task_index < len(todo_list):
        del todo_list[task_index]
        print("Task deleted!")
    else:
        print("Invalid task index.")

# Function to save tasks to a JSON file
def save_tasks():
    with open("todo_list.json", "w") as file:
        json.dump(todo_list, file)

# Function to load tasks from a JSON file
def load_tasks():
    try:
        with open("todo_list.json", "r") as file:
            global todo_list
            todo_list = json.load(file)
    except FileNotFoundError:
        # Handle file not found error
        pass

# Main application loop
def main():
    load_tasks()
    while True:
        print("\n===== Simple To-Do List =====")
        print("1. Add Task")
        print("2. Mark Task as Completed")
        print("3. View Tasks")
        print("4. Delete Task")
        print("5. Save and Exit")

        choice = input("Enter your choice (1-5): ")
        if choice == "1":
            add_task()
        elif choice == "2":
            complete_task()
        elif choice == "3":
            view_tasks()
        elif choice == "4":
            delete_task()
        elif choice == "5":
            save_tasks()
            break
        else:
            print("Invalid choice. Please try again.")

# Run the application
if __name__ == "__main__":
    main()