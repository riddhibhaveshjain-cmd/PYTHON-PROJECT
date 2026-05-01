def task():
    tasks = []
    print("---welcome to the task management app---")

    total_task = int(input("enter how many task you want to add = "))
    for i in range(1,total_task+1):
        task_name = input(f"enter task {i} =")
        tasks.append(task_name)

    print(f"Today's tasks are\n{tasks}")

    while True:
        operation = int(input("Enter 1-Add\n2-update\n3-delete\n4-View\n5-Exit/stop/"))

        def add():
            a = input("Enter the task you want to add =")
            tasks.append(add)
            print(f"Task {add} has been sucessfully added...")

        if operation == 1:
            add()

task()