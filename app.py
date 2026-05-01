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
            tasks.append(a)
            print(f"Task {add} has been sucessfully added...")

       
        def update():
            update_value = input("Enter the task name you want to update =")
            if update_value in tasks:
                up = input("Enter new task =")
                ind = tasks.index(update_value)
                tasks[ind] = up
                print(f"Updated Task {up}")

        def view():
            print(f"Total task = {tasks}")

        def delete():
            del_val = input("Enter the task name you want to delete =")
            if del_val in tasks:
                ind = tasks.index(del_val)
                del tasks[ind]
                print(f"task {del_val} has been sucessfully deleted")

        def exit():
            print("closing the process")
          

        if operation == 1:
            add()

        elif operation == 2:
            update()

        elif operation ==3:
            view()

        elif operation ==4:
            delete()

        elif operation == 5:
            exit()
            break
task()

        