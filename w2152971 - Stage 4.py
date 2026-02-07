#Author: Vipura Devnak
#Date: 15th of April 2025

import json
import tkinter as tk   # Core GUI library
from tkinter import ttk   # Themed widgets for better-looking GUI
from datetime import datetime   # For working with date and time

#Define the Task class to represent individual tasks
class Task:
    def __init__(self, name, description, priority, due_date):
        self.name = name
        self.description = description
        self.priority = priority
        self.due_date = due_date

#Method to convert the Task object into a dictionary
    def to_dict(self):      
        return {
            "name": self.name,
            "description": self.description,
            "priority": self.priority,
            "due_date": self.due_date
        }

#Define the TaskManager class
class TaskManager:    #Class to manage a list of tasks
    def __init__(self, json_file='tasks.json'):   
        self.json_file = json_file    #File path to store tasks
        self.tasks = []    #List to hold Task objects
        self.load_tasks_from_json()   #Load tasks when object is created


#Load tasks from the JSON file
    def load_tasks_from_json(self):
        try:
            with open(self.json_file, 'r') as f: 
                task_dicts = json.load(f)   #Load list of task dictionaries
                self.tasks = [Task(**task) for task in task_dicts]    #Convert each dictionary to a Task object
        except (FileNotFoundError, json.JSONDecodeError):   #If file is missing or corrupted, start with an empty task list
            self.tasks = []

#Filter tasks based on name, priority, or due date
    def get_filtered_tasks(self, name_filter=None, priority_filter=None, due_date_filter=None):
        filtered = self.tasks  #Start with all tasks
        if name_filter:  #Apply name filter if provided
            filtered = [task for task in filtered if name_filter.lower() in task.name.lower()]
        if priority_filter and priority_filter != "All":   #Apply priority filter (if not set to "All")
            filtered = [task for task in filtered if task.priority.lower() == priority_filter.lower()]
        if due_date_filter:   #Apply due date filter if provided
            filtered = [task for task in filtered if task.due_date == due_date_filter]
        return filtered   #Return the filtered list

#Sort tasks based on a given attribute like name, priority, etc
    def sort_tasks(self, sort_key='name'):   
        reverse = False    #Default is ascending order
        if sort_key.startswith("-"):    #If key starts with "-", sort in descending order
            sort_key = sort_key[1:]
            reverse = True
        self.tasks.sort(key=lambda task: getattr(task, sort_key), reverse=reverse)    #Sort the tasks list based on the given key

#Class to create the GUI interface
class TaskManagerGUI:
    def __init__(self, root):   #Root window of the GUI
        self.root = root
        self.root.title("Personal Task Manager")
        self.task_manager = TaskManager()   #Create TaskManager instance
        self.sort_order = {}
        self.setup_gui()   #Build the GUI layout
        self.populate_tree(self.task_manager.tasks)    #Display tasks

    def setup_gui(self):

        self.root.title("Personal Task Manager")  #Set window title
        self.root.geometry("900x600")   #Set window size
        self.root.configure(bg="white")  #Set background color

        #Header
        tk.Label(self.root, text="Task Manager", font=("Helvetica", 24, "bold"), bg="white").pack(pady=5)

        #Filter frame
        filter_frame = ttk.LabelFrame(self.root, text="Search and Filter")
        filter_frame.pack(fill="x", padx=10, pady=5)

        #Filter options
        ttk.Label(filter_frame, text="Name:").grid(row=0, column=0, padx=5, pady=5)
        self.name_entry = ttk.Entry(filter_frame)
        self.name_entry.grid(row=0, column=1, padx=5, pady=5)

        #Priority filter
        ttk.Label(filter_frame, text="Priority:").grid(row=0, column=2, padx=5, pady=5)
        self.priority_combo = ttk.Combobox(filter_frame, values=["All", "High", "Medium", "Low"], state="readonly")
        self.priority_combo.set("All")
        self.priority_combo.grid(row=0, column=3, padx=5, pady=5)

        #Due date filter
        ttk.Label(filter_frame, text="Due Date (YYYY-MM-DD):").grid(row=0, column=4, padx=5, pady=5)
        self.due_date_entry = ttk.Entry(filter_frame)
        self.due_date_entry.grid(row=0, column=5, padx=5, pady=5)

        #Apply filter button
        ttk.Button(filter_frame, text="Filter", command=self.apply_filter).grid(row=0, column=6, padx=5, pady=5)

        #Treeview for tasks
        self.tree = ttk.Treeview(self.root, columns=("name", "description", "priority", "due_date"), show="headings")
        self.tree.heading("name", text="Name", command=lambda: self.sort_tasks("name"))
        self.tree.heading("description", text="Description", command=lambda: self.sort_tasks("description"))
        self.tree.heading("priority", text="Priority", command=lambda: self.sort_tasks("priority"))
        self.tree.heading("due_date", text="Due Date", command=lambda: self.sort_tasks("due_date"))
        self.tree.pack(fill="both", expand=True, padx=10, pady=5)

        #Footer
        footer = tk.Frame(self.root, bg="white")
        footer.pack(fill="x", side="bottom")
        tk.Button(footer, text="Exit", font=("Helvetica", 10, "bold"), width=10, bg="#d9d9d9", command=self.root.quit).pack(side="right", padx=10, pady=5)


#Fill the treeview with a list of tasks
    def populate_tree(self, tasks):
        for i in self.tree.get_children():  #Clear any existing rows
            self.tree.delete(i)
        for task in tasks:    #Add each task to the table
            self.tree.insert("", "end", values=(task.name, task.description, task.priority, task.due_date))

#Collect filter values from input fields and apply them
    def apply_filter(self):
        name = self.name_entry.get().strip()  #Get entered name
        priority = self.priority_combo.get()
        due_date = self.due_date_entry.get().strip()
        filtered = self.task_manager.get_filtered_tasks(name, priority, due_date)   #Get the filtered list from TaskManager
        self.populate_tree(filtered)

#Sort tasks by the selected column and toggle the sort orde
    def sort_tasks(self, key):
        current = self.sort_order.get(key, False)
        self.task_manager.tasks.sort(key=lambda task: getattr(task, key), reverse=not current)
        self.sort_order[key] = not current
        self.populate_tree(self.task_manager.tasks)

#Start the application
if __name__ == "__main__":
    root = tk.Tk()   #Create the main window
    app = TaskManagerGUI(root)   #Start the GUI application
    root.mainloop()   #Keep the window open
