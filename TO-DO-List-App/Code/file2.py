from file1 import*
#Function to marked completed Tasks 
def complete_task(tasks):
    try:
        view_tasks(tasks) # view Tasks First
        if not tasks:
            print("There are no tasks to complete.")
            return

        try:
            completed_task = int(input("Enter the # of completed task: "))
            if completed_task > 0 and completed_task <= len(tasks):
                tasks[completed_task - 1].append("completed 👌")
            else:
                print(f"Task #{completed_task} was not found.")
        except ValueError:
            print("Invalid input. Please enter a valid task number.")
            return

        view_tasks(tasks)
    except Exception as e:
        print(f"An error occurred: {e}")

#-----------------------------------------------------------------
# Function to delete a task
def delete_task(tasks):
    try:
        if not tasks:
            print("There are no tasks to delete.")
            return

        view_tasks(tasks)

        try:
            task_to_delete = int(input("Enter the # to delete: "))
            if task_to_delete > 0 and task_to_delete <= len(tasks):
                tasks.pop(task_to_delete-1)
                print(f"Task {task_to_delete} has been removed.")
            else:
                print(f"Task #{task_to_delete} was not found.")
        except ValueError:
            print("Invalid input. Please enter a valid task number.")
    except Exception as e:
        print(f"An error occurred: {e}")

#-----------------------------------------------------------------
# Function to add details to a task
def add_details(tasks):
    try:
        if not tasks:
            print("There are no tasks to add details to.")
            return

        view_tasks(tasks)

        try:
            task_index = int(input("Enter the # task to add details: "))
            if task_index > 0 and task_index <= len(tasks):
                detail = input("Enter Task details: ")
                tasks[task_index - 1][3] = detail
                print("Details added successfully!")
            else:
                print(f"Task #{task_index} was not found.")
        except ValueError:
            print("Invalid input. Please enter a valid task number.")
    except Exception as e:
        print(f"An error occurred: {e}")

#-----------------------------------------------------------------
# Function to sort tasks by priority
def sort_by_priority(tasks):
    if not tasks:
        print("The list is empty")
        return
    PRI = {"HIGH": 3, "MEDIUM": 2, "LOW": 1}
    print("Which do you need: Ascending or Descending?")
    print("1. Ascending")
    print("2. Descending")
    option = int(input("Enter your choice: "))
    if option == 1:
        for i in range(len(tasks)):
            for j in range(len(tasks) - 1):
                pri_1 = tasks[j][1]
                pri_2 = tasks[j + 1][1]
                if PRI[pri_1] < PRI[pri_2]:
                    temp = tasks[j]
                    tasks[j] = tasks[j + 1]
                    tasks[j + 1] = temp
        print("Tasks After Sorting According to Ascending priority:")
        view_tasks(tasks)

    elif option == 2:
        for i in range(len(tasks)):
            for j in range(len(tasks) - 1):
                pri_1 = tasks[j][1]
                pri_2 = tasks[j + 1][1]
                if PRI[pri_1] > PRI[pri_2]:
                    temp = tasks[j]
                    tasks[j] = tasks[j + 1]
                    tasks[j + 1] = temp
        print("Tasks After Sorting According to Descending priority:")
        view_tasks(tasks)


#-----------------------------------------------------------------
# Function to sort tasks by due date
def sort_by_due_date(tasks):
    try:
        for i in range(1, len(tasks)):
            current_task = tasks[i]
            j = i - 1
            while j >= 0 and datetime.strptime(tasks[j][2], '%d-%m-%Y') > datetime.strptime(current_task[2], '%d-%m-%Y'):
                tasks[j + 1] = tasks[j]
                j -= 1
            tasks[j + 1] = current_task
        view_tasks(tasks)
    except Exception as e:
        print(f"An error occurred while sorting tasks by due date: {e}")

