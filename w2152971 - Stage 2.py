#Author: Vipura Devnak
#Date: 15th of March 2025

#a program to store tasks including details like task name, description, priority, and due date, read tasks, update tasks and delete tasks.


# List to store tasks
tasks = []

# Function to add a task
def add_task():
    task_name = input("Enter task name: ")  # Prompt the user for the task name
    
    # Check if the task name already exists in the task list    
    for task in tasks:
        if task["name"] == task_name: # check if the task name already exists
            print("\nTask name already exists")
            return  # Exit the function if task name is duplicate
    
    # Get task description from the user    
    description = input("Enter task description: ")

    # Loop to ensure valid priority input    
    while True:
        priority = input("Enter the task priority (high/medium/low): ")
        # Validate priority input        
        if priority.lower() not in ["high", "medium", "low"]:    # check if the user entered the valid inputs
            print("Invalid priority. Please enter a valid priority (high/medium/low)") 
            continue  # Repeat the loop if input is invalid
        break  # Exit the loop when valid input is received 

    # Prompt for due date   
    due_date = input("Enter due date (YYYY-MM-DD): ")
    
    # Create a task dictionary with user inputs    
    task = {
        "name": task_name,
        "description": description,
        "priority": priority,
        "due_date": due_date
    }
    
    tasks.append(task)  # Add the new task to the global task list
    save_tasks_to_file()  # Save the updated task list to the file
    
    print(f"\nTask '{task_name}' added successfully!\n")
    while True:  # Loop to ask user if they want to create another task
        choice = input("\nDo you want to create another task? (yes/no): ")
        
        # Recursively call add_task() if user wants to add another task
        if choice.lower() == "yes":
            add_task()
        elif choice.lower() == "no": # Return to the main menu if user chooses not to add more tasks
            return
        else:  # Handle invalid input
            print("Invalid input. Please enter a valid response (yes/no)")
            continue  # Repeat the loop on invalid input
        break  # Exit the loop if input is valid

# Function to view tasks
def view_task():
    task_name = input("\nEnter the task name to search: ").strip()
    found = False # Flag to track if the task is found

    for task in tasks:  
        if task["name"].lower() == task_name.lower():  # Perform a case-insensitive comparison
            print("\nTask Found:")
            print(f"Task name   : {task['name']}")
            print(f"Description : {task['description']}")
            print(f"Priority    : {task['priority']}")
            print(f"Due Date    : {task['due_date']}\n")
            found = True   # Set the flag to True since task is found
            break  # Exit loop since task is found
    
    if not found:  # If no task was found, display a message
        print("\nTask not found.\n")

    # Ask the user if they want to read another task
    while True:
        choice = input("\nDo you want to read another task? (yes/no): ")
        if choice.lower() == "yes":
            view_task()
        elif choice.lower() == "no":
            return
        else:
            print("Invalid input. Please enter a valid response (yes/no)")
            continue

# Function to update a task
def update_task():
    if not tasks:  # Check if the task list is empty
        print("\nNo tasks available to update.\n")
        return   # Exit the function if no tasks are available
    
    #Prompt user to enter the name of the task to update
    task_name = input("\nEnter the name of the task you want to update: ").strip()
    found = False  # Flag to track if the task is found

    # Loop through the list of tasks to find a match
    for task in tasks:
        if task["name"].lower() == task_name.lower():  #Case-insensitive search
            print("\nTask Found! Enter new details:")

            # Prompt for new values; keep existing values if input is empty
            task["name"] = input("Enter new task name (or press Enter to keep unchanged): ") or task["name"]
            task["description"] = input("Enter new description (or press Enter to keep unchanged): ") or task["description"]
            task["priority"] = input("Enter new priority (Low/Medium/High) (or press Enter to keep unchanged): ") or task["priority"]
            task["due_date"] = input("Enter new due date (YYYY-MM-DD) (or press Enter to keep unchanged): ") or task["due_date"]
            save_tasks_to_file()  # Save updated tasks to file
            print("\nTask updated successfully!\n")
            found = True  # Set flag to True since task was found and updated
            break   # Exit the loop after updating the task

    # If no task was found, notify the user 
    if not found:
        print("\nTask not found.\n")

    # Ask the user if they want to update another task
    while True:
        choice = input("\nDo you want to update another task? (yes/no): ")
        if choice.lower() == "yes":
            update_task()   # Recursively call update_task to update another task
        elif choice.lower() == "no":
            return  # Return to the main menu
        else: # Invalid input; prompt again
            print("Invalid input. Please enter a valid response (yes/no)")
            continue
    


# Function to delete a task
def delete_task():
    if not tasks:  # Check if the task list is empty
        print("\nNo tasks available to delete.\n")
        return  # Exit the function if no tasks are available

    # Prompt user for the task name to delete
    task_name = input("\nEnter the name of the task you want to delete: ").strip()

    # Iterate through the task list to find the matching task
    for task in tasks:  

        # Perform a case-insensitive match for the task name
        if task["name"].lower() == task_name.lower():  # Case-insensitive match
            while True:  # Confirmation loop to ensure user wants to delete the task
                confirm = input(f"Are you sure you want to delete '{task['name']}'? (yes/no): ").strip().lower()

                # If user confirms deletion                
                if confirm == "yes":
                    tasks.remove(task)   # Remove the task from the list
                    save_tasks_to_file() # Save the updated task list to file
                    print(f"\nTask '{task['name']}' deleted successfully!\n")
                    return  # Exit function after deletion
                elif confirm == "no":
                    print("\nTask not deleted.\n")
                    return  # Exit function if user cancels
                else:
                    print("\nInvalid input, please enter 'yes' or 'no'.\n")  # If input is invalid, prompt again

    print("\nTask not found.\n")  # Runs only if no task matches

def load_tasks():
    global tasks  # Access the global tasks list
    try:
        # Open the file in read mode
        with open("tasks.txt", "r") as f:
            tasks = []  # Initialize an empty list to store tasks
            for line in f:  # Read each line from the file
                parts = line.strip().split("|")  # Use "|" as a delimiter
                
                # Ensure the line contains exactly 4 components before creating a task                
                if len(parts) == 4:
                    # Create a task dictionary using the split values
                    task = {
                            "name": parts[0],
                            "description": parts[1],
                            "priority": parts[2],
                            "due_date": parts[3]
                            }
                    tasks.append(task)  # Add the task to the global tasks list
    except FileNotFoundError:
        # If the file does not exist, initialize an empty task list
        tasks = []

def save_tasks_to_file():
    # Open the file in write mode (overwrites existing content)
    with open("tasks.txt", "w") as f:  # "w" mode overwrites the file
        for task in tasks:  # Loop through each task in the global tasks list
            # Write task details to the file, separated by "|"
            f.write(f"{task['name']}|{task['description']}|{task['priority']}|{task['due_date']}\n")

# Main function to interact with user
def main():
    load_tasks()  # Load existing tasks from file
    while True:  # Infinite loop to continuously display the menu
        print("\nSelect an Option:")
        print("1. Create a task")
        print("2. View tasks")
        print("3. Update a task")
        print("4. Delete a task")
        print("5. Exit")

        try:
            # Get user input and convert it to an integer
            choice = int(input("\nEnter your choice: "))
            # Perform the action based on user's choice
            if choice == 1:
                add_task()  # Call function to create a task
            elif choice == 2:
                view_task()  # Call function to view tasks
            elif choice == 3:
                update_task()  # Call function to update a task
            elif choice == 4:
                delete_task()  # Call function to delete a task
            elif choice == 5:
                # Confirm exit from the program
                confirm_exit = input("\nAre you sure you want to exit? (yes/no): ").strip().lower()
                
                # Exit the program if user confirms
                if confirm_exit == "yes":
                    print("\nExiting program. Goodbye!")
                    break  # Break the loop to end the program
                else:
                    print("\nReturning to menu...\n")  # Return to menu if user cancels exit
            else:  # Handle invalid menu options
                print("\nInvalid input. Please enter a number between 1 and 5.\n")
        except ValueError:
            # Handle non-integer input gracefull
            print("\nInvalid input. Please enter a number between 1 and 5.\n")

# Run the program
if __name__ == "__main__":
    main()