# importing imports
from file1 import*
from file2 import*
from user import*

#-----------------------------------------------------------------
# main function  
def main():
    try: 
        username = authenticate_user()  # get User name of Current User 
        tasks = load_tasks(username)    # Load saved Tasks from file 
        print(f"Welcome to 'The To Do List' app, {username}! 😀😀)")

        while True:
            print("\n")
            print("Please select one of the following options")
            print("------------------------------------------")
            print("1. Add a task ➕", end="  ")
            print("2. Delete a task ❌", end="  ")
            print("3. View tasks 📃", end="  ")
            print("4. Sort tasks by due date 📅", end="  ")
            print("5. Sort tasks by priority 📖", end="  ")
            print("6. Complete a task ✅", end="  ")
            print("7. Add details to a task ✍️", end="  ")
            print("8. Quit 👋")

            choice = input("Enter your choice: ")

            # Check Choices 
            if choice == "1":
                add_task(username,tasks)
            elif choice == "2":
                delete_task(tasks)
            elif choice == "3":
                view_tasks(tasks)
            elif choice == "4":
                sort_by_due_date(tasks)
            elif choice == "5":
                sort_by_priority(tasks)
            elif choice == "6":
                complete_task(tasks)
            elif choice == "7":
                add_details(tasks)
            elif choice in ["8","q"]:
                update_tasks(username, tasks)
                break
            else:
                print("Invalid input. Please try again.")

    except KeyboardInterrupt:  # handle any KeyboardInterrupt error
        print("\nProgram interrupted. Exiting gracefully.")
    finally:
        update_tasks(username, tasks) # save all changes before exit
        print("Goodbye 👋👋")   

    

if __name__ == "__main__":
    main()
