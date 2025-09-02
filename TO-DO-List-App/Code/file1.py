# imports
import json
from datetime import datetime
#-----------------------------------------------------------        

# Function to load tasks for a specific user
def load_tasks(username):
    try:
        with open(f"{username}_tasks.json", "r") as task_file: 
            tasks = list(json.load(task_file).values()) 
        return tasks
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        return []

#-----------------------------------------------------------
# Function to update tasks for a specific user
def update_tasks(username, tasks):
    try:
        json_tasks = json.dumps(dict(enumerate(tasks)), indent=4)
        with open(f"{username}_tasks.json", "w") as task_file:
            task_file.write(json_tasks)
    except Exception as e:
        print(f"An error occurred while updating tasks: {e}")

#-----------------------------------------------------------
# Function to add a task for To Do List 
def add_task(username ,tasks):
    try:
        task = []
        task_desc = input("Please enter a task: ")
        task.append(task_desc)

        while True:
            task_priority = input("Please enter task priority (Low,Medium,High): ").upper()
            if task_priority in ["HIGH", "MEDIUM", "LOW"]:
                task.append(task_priority)
                break
            else:
                print("Invalid input! Please choose Low,Medium,High.")

        while True:
            task_date = input("Please enter task date in the format day-month-year: ")
            try:
                datetime.strptime(task_date, '%d-%m-%Y') # check format of input date 
                break
            except ValueError:
                print("Invalid date format! Please enter the date in the format day-month-year (e.g., 10-02-2024).")

        task.append(task_date)

        task_details = input("Please enter task details. If not available, press 'n': ")
        if task_details.lower() == "n":
            task.append("has no details yet")
        else:
            task.append(task_details)

        tasks.append(task)
        update_tasks(username, tasks) # update file every added task
        print(f"Task '{task_desc}' added to the list.")
    except Exception as e:
        print(f"An error occurred: {e}")
        
#----------------------------------------------------------------
# Function to view tasks for user 
def view_tasks(tasks):
    if not tasks:
        print("There are no tasks currently.")
    else:
        for i, task in enumerate(tasks):
            status = task[4] if len(task) >= 5 else "Not completed"
            print(f"{i + 1}. {task[0]} - deadline is {task[2]} - priority is {task[1]} - details: {task[3]} - status: {status}")