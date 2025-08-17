tasks=[]
def addTask():
    task =input("Please Enter a task ")
    tasks.append(task)
    print(f"Task '{task}' added to the list.")  

def listTask():
    if not tasks:
        print("There are no tasks Currently")
    else:
        print("Current Tasks:")
        for index,task in enumerate(tasks):
            print(f"Task #{index}.{task}")

def deleteTask():
    listTask()
    try:
        tasktoDelete = int(input("Enter the #  to Delete "))
        if tasktoDelete>=0 and tasktoDelete<len(tasks):
            tasks.pop(tasktoDelete)
            print(f"Task #{tasktoDelete} has been removed")
        else:
            print(f"Task #{tasktoDelete} was not found")
    except:
        print("Invalid Input") 


if __name__=="__main__":
    print("Welcome to the to do list app:")
    while True:
        print("Please Select one of the options\n")
        print("-----------------------------------")
        print("1 - Add a new Task")
        print("2 - Delete  a Task")
        print("3 - Lists  Task")
        print("4 - Quit") 

        choice = int(input("Enter a choice "))
        if(choice==1):
            addTask()
        elif(choice==2):
            deleteTask()
        elif(choice==3):
            listTask()
        elif(choice==4):
            break

        else:
            print("Invalid Input ")