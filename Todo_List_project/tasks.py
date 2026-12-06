task = []

def add_task():
    new_task = input('Ad your task' if len(task) > 0 else 'Add your first task: ').strip().title()
    if not new_task:
        print('Error: Task cannot be empty!\n')
    else:
        task_dict = {'Title':new_task,
                     'Done':False}
        task.append(task_dict)
        print('Task added!\n')
        

def view_task_list ():
    if not task:
        print('Your list task is empty!')
    
    else:
        for index, t in enumerate(task, start=1):
            status = '✔' if t['Done'] == True else '.'
            print(f"{index}- {t['Title']}{status}")
        
        input(f'\nPress Enter to return to menu...')