import json
import time

def start_menue():
     print('''================================
        TASK MANAGER
================================
1. Add a task
2. View tasks
3. Mark task as completed
4. Edit a task
5. Delete a task
6. Task statistics
7. Exit
--------------------------------
Choose an option (1-7)
''')

def add_task(title, desc, priority, due_date, id):
        if desc =="":
             desc = "none"
        
        if due_date == "":
             due_date = "none"
        
        match priority:
             case "1":
                  priority = "High"
             
             case "2":
                  priority = "Medium"
        
             case "3":
                  priority = "Low"

        temp_data = {
    "ID": id,
    "Title": title,
    "Description": desc,
    "Priority": priority,
    "Due Date": due_date,
    "Status" : "pending"
}

        with open("data.txt", "a") as f:
             f.write(json.dumps(temp_data))
             f.write("\n")

        print("Added Successfully!!")

def view_tasks():
        print("============ALL TASKS===========\n")
        try:
                with open("data.txt", "r") as f:
                        for line in f:
                               task = json.loads(line)
                               print(f"ID : {task['ID']}", f"Title : {task['Title']}", f"Description : {task['Description']}",f"Priority : {task['Priority']}",f"Due-Date : {task['Due Date']}", f"Status : {task['Status']}",sep = "\n")
                               print("==============================")
                                                             
        except FileNotFoundError:
               print("No Tasks")

def get_id():
        try:
                with open("ID.txt", "r") as f:
                        content = (f.read().strip())
                        if content == "":
                               last_id = 0
                        else:
                               last_id = int(content)
                
                new_id = last_id + 1
                with open("ID.txt", "w") as f:
                      f.write(str(new_id))
                return new_id
                
        except FileNotFoundError:
                new_id = 1
                with open("ID.txt", "w") as f:
                      f.write(str(new_id))
                return new_id     

def mark_comp():
        try:
                flag = 0
                with open("data.txt", "r") as f:
                        content = f.read()
                        if content == "":
                                print("You task list is empty!")
                        else:
                                view_tasks()
                                while True:
                                        tasks = []
                                        comp_id = int(input("Enter the ID of the completed Task: "))
                                        with open("data.txt", "r") as f:
                                                for line in f:
                                                        task = json.loads(line)
                                                        if task['ID'] == comp_id:
                                                                task["Status"] = "Completed"
                                                                json.dumps(task)
                                                                print("Updated Successfully!")
                                                                flag = 1
                                                        tasks.append(task)
                                                
                                        if flag !=1:
                                                print("Print Invalid Id. Try Again")
                                        if flag == 1:
                                                with open("data.txt", "w") as f:
                                                        for task in tasks:
                                                                f.write(json.dumps(task) + "\n")
                                        break


        except FileNotFoundError:
               print("You task list is empty!")

def edit_tasks():
        view_tasks()
        edit_id = int(input("Enter the ID of the task to edit: "))
        with open("data.txt", "r") as f:
                for line in f:
                        task = json.loads(line)
                        if edit_id == task['ID']:
                             
                                print('''What do you wish to change ? 
                                Enter 1 for Title: 
                                Enter 2 for Discription: 
                                Enter 3 for Priority: 
                                Enter 4 for Due Date: ''')
                                change_item = int(input("Enter the number: "))

                                match change_item:
                                        case 1:
                                                new_title = input("New Title: ")
                                                tasks = []
                                                try:
                                                        with open("data.txt", "r") as f:
                                                                content = f.read()
                                                                if content == "":
                                                                        print("No tasks in your to do list")
                                                                else:
                                                                        with open("data.txt", "r") as f:
                                                                                for line in f:
                                                                                        task = json.loads(line)
                                                                                        if task['ID'] == edit_id:
                                                                                                task['Title'] = new_title
                                                                                        tasks.append(task)
                                                                with open("data.txt", "w") as f:
                                                                        for task in tasks:
                                                                                f.write(json.dumps(task) + "\n")

                                                
                                                except FileNotFoundError:
                                                        print("Your task list in empty!")
                                        case 2:
                                                new_desc = input("New Discription: ")
                                                tasks = []
                                                try:
                                                        with open("data.txt", "r") as f:
                                                                content = f.read()
                                                                if content == "":
                                                                        print("No tasks in your to do list")
                                                                else:
                                                                        with open("data.txt", "r") as f:
                                                                                for line in f:
                                                                                        task = json.loads(line)
                                                                                        if task['ID'] == edit_id:
                                                                                                task['Description'] = new_desc
                                                                                        tasks.append(task)
                                                                with open("data.txt", "w") as f:
                                                                        for task in tasks:
                                                                                f.write(json.dumps(task) + "\n")

                                                
                                                except FileNotFoundError:
                                                        print("Your task list in empty!")
                                        case 3:
                                                print('''New Priority:
                                                1. High
                                                2. Medium
                                                3. Low''')
                                                new_priority = input("Choose (1–3): ")
                                                match new_priority:
                                                        case '1':
                                                                tasks = []
                                                                try:
                                                                        with open("data.txt", "r") as f:
                                                                                content = f.read()
                                                                                if content == "":
                                                                                        print("No tasks in your to do list")
                                                                                else:
                                                                                        with open("data.txt", "r") as f:
                                                                                                for line in f:
                                                                                                        task = json.loads(line)
                                                                                                        if task['ID'] == edit_id:
                                                                                                                task['Priority'] = "High"
                                                                                                        tasks.append(task)
                                                                        with open("data.txt", "w") as f:
                                                                                for task in tasks:
                                                                                        f.write(json.dumps(task) + "\n")
                                                                except FileNotFoundError:
                                                                        print("Your task list in empty!")
                                                        case '2':
                                                                tasks = []
                                                                try:
                                                                        with open("data.txt", "r") as f:
                                                                                content = f.read()
                                                                                if content == "":
                                                                                        print("No tasks in your to do list")
                                                                                else:
                                                                                        with open("data.txt", "r") as f:
                                                                                                for line in f:
                                                                                                        task = json.loads(line)
                                                                                                        if task['ID'] == edit_id:
                                                                                                                task['Priority'] = "Medium"
                                                                                                        tasks.append(task)
                                                                        with open("data.txt", "w") as f:
                                                                                for task in tasks:
                                                                                        f.write(json.dumps(task) + "\n")
                                                                except FileNotFoundError:
                                                                        print("Your task list in empty!")
                                                        case '3':
                                                                tasks = []
                                                                try:
                                                                        with open("data.txt", "r") as f:
                                                                                content = f.read()
                                                                                if content == "":
                                                                                        print("No tasks in your to do list")
                                                                                else:
                                                                                        with open("data.txt", "r") as f:
                                                                                                for line in f:
                                                                                                        task = json.loads(line)
                                                                                                        if task['ID'] == edit_id:
                                                                                                                task['Priority'] = "Low"
                                                                                                        tasks.append(task)
                                                                        with open("data.txt", "w") as f:
                                                                                for task in tasks:
                                                                                        f.write(json.dumps(task) + "\n")
                                                                except FileNotFoundError:
                                                                        print("Your task list in empty!")
                                        case 4:
                                                new_due_date = input("Due date (DD-MM-YYYY or leave blank): ")
                                                tasks = []
                                                try:
                                                        with open("data.txt", "r") as f:
                                                                content = f.read()
                                                                if content == "":
                                                                        print("No tasks in your to do list")
                                                                else:
                                                                        with open("data.txt", "r") as f:
                                                                                for line in f:
                                                                                        task = json.loads(line)
                                                                                        if task['ID'] == edit_id:
                                                                                                task['Due Date'] = new_due_date
                                                                                        tasks.append(task)
                                                                with open("data.txt", "w") as f:
                                                                        for task in tasks:
                                                                                f.write(json.dumps(task) + "\n")
                                                except FileNotFoundError:
                                                        print("Your task list in empty!")
        print("Successfully Updated!")

def del_task():
        view_tasks()
        tasks=[]
        del_id = int(input("Enter the ID of the task to DELETE: "))
        check = input("Are you Sure ? : ").lower()
        if check == 'yes':
                try:
                        with open("data.txt", "r") as f:
                                for line in f:
                                        task = json.loads(line)
                                        if del_id == task['ID']:
                                                continue
                                        else:
                                                tasks.append(task)
                                with open("data.txt", "w") as f:
                                                for task in tasks:
                                                        f.write(json.dumps(task) + "\n")
                        print("Successfully Updated")
                                
                except FileNotFoundError:
                        print("Your task list is empty!!")
        else:
                pass

def stat_task():
        pending_tasks = 0
        completed_tasks = 0
        total_task = 0
        with open("data.txt", "r") as f:
                for line in f:
                        task = json.loads(line)
                        total_task +=1
                        if task['Status'] == "pending":
                                pending_tasks+=1
                        elif task['Status'] == "Completed":
                                completed_tasks+=1
        
        comp_rate = (completed_tasks/total_task)*100
        print("======Tasks Stitistics==============")
        print(f"Total Tasks: {total_task}", f"Completed: {completed_tasks}", f"Pending: {pending_tasks}", f"Completion Rate: {comp_rate:.2f}", sep = "\n")

                        
        
        
while True:
        
        start_menue()
        choice = int(input("Enter Choice: "))

        match choice:
                case 1:
                        print("------ Add New Task ------")
                        id = get_id()
                        title = input("Title: ").capitalize()
                        desc = input("Description (optional): ").capitalize()
                        print('''Priority:
                        1. High
                        2. Medium
                        3. Low''')
                        priority = input("Choose (1–3): ")
                        due_date = input("Due date (DD-MM-YYYY or leave blank): ")
                        add_task(title, desc, priority, due_date, id)

                case 2:
                        print("------ View Tasks ------")
                        view_tasks()
                
                case 3:
                        print("------Mark task as completed------")
                        mark_comp()
                case 4:
                        print("======Edit a task==============")
                        edit_tasks()
                case 5:
                        print("======Delete a task==============")
                        del_task()
                case 6:
                        stat_task()
                case 7:
                        print("Exiting program")
                        for i in range(0, 10):
                                print(".", end= " ", flush=True)
                                time.sleep(0.5)
                        print("")
                        time.sleep(3)
                        print("Program Terminated! Goodbye")
                        break