tasks = []

def add_task(task):
    tasks.append(task)
    print("Task added successfully")

def view_tasks():
    if not tasks:
        print("No tasks available")
    else:
        print("Your Tasks:")
        for index, task in enumerate(tasks, start=1):
            print(f"{index}. {task}")

add_task("Complete Git lab")
add_task("Study Python")
view_tasks()