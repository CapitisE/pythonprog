#Asking for user's name and welcoming them to the app
user = input("Enter your name: ") 
print(f"Hi {user}, Welcome to your To-Do App. What would you like to do today? \n")

todo = [] #empty because the user has not added any tasks yet

def collect_input():
    cmd = input("Type 'add' to add a new task \nType 'view' to view your tasks \n"
      "Type 'edit' to edit a task \nType 'remove' to delete a task \n"
      "Type 'clear' to delete all tasks \nType 'quit' to close the app. \n\n")
    formatted_input = cmd.strip().lower() #formatting the input to make it easier to process and avoid errors
    #telling the app what to do based on the user's input
    if formatted_input == 'add':
        add()
    elif formatted_input == 'view':
        view()
    elif formatted_input == 'edit':
        edit()
    elif formatted_input == 'remove':
        remove()
    elif formatted_input == 'clear':
        clearall()
    elif formatted_input == 'quit':
        return "quit" #this is necessary to introduce a condition for the while loop to break and close the app
    return     


def add():
    task = input("Enter a task below:\n")
    if type(task) == str:
        todo.append(task)
        print("Task added successfully.\n")
    else:
        print("Incorrect input. Kindly enter a task.\n") #returning to the main loop to allow the user to try again


def view():
    if len(todo) == 0:
        print ("No tasks added yet.\n")
    else:
        for i, item in enumerate(todo):
            #enumerate is used to get the index of the item in the list, which is then used to display the
            #task number to the user. It displays the elements of the list line by line, as opposed to one long
            #horizontal list.
            print(f'{i+1}: {item}')
        print("") #this is to create an empty line between the list of tasks and the next input prompt


def edit():
    view()
    alter = input("Enter the number of the task you want to edit e.g. 1 for the first task:\n")
    if not alter.isdigit():
        print("Incorrect input. Kindly enter a number.\n")
        return
    index = int(alter) - 1
    if index < 0 or index >= len(todo): #prevents the user from entering an index that is out of range
        print("Incorrect input. Kindly enter the number of an existing task.\n")
        return

    new_task = input("Enter the edited version of the task.\n")
    if type(new_task) == str:
        todo[index] = new_task
        #this allows the user to edit a task without worrying about the format of indexing in python
        print("Task edited successfully.\n")
    else:
        print("Incorrect input. Kindly enter a task.\n")
    return
 
    

def remove():
    view()
    key = input("Enter the index of the task you want to delete e.g. 1 for the first task:\n")
    if not key.isdigit():
        print("Incorrect input. Kindly enter a number.\n")
        return 

    index = int(key) - 1
    if index < 0 or index >= len(todo): #prevents the user from entering an index that is out of range
        print("Incorrect input. Kindly enter a number.\n")
        return        
    del todo[index]


def clearall():
    response = input("Do you really want to delete all tasks? \n Yes or No\n")
    if response.lower() == "yes":
        todo.clear()
        print("All tasks deleted successfully.\n")


#setting a condition to allow the user to keep using the app until they choose to quit
while True:
    status = collect_input()
    if status == 'quit': #once user types quit, the loop will break and the app will close
        break