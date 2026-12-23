from tasks import add_task, view_task_list, toggle_task, remove_task
from ui import show_menu, display_tasks
from storage import load_tasks


def main():
    
    tasks = load_tasks()
    display_tasks(tasks)
    
    actions = {'1': ('Add new task', add_task),
        '2': ('View task list', view_task_list),
        '3': ('Complete / Uncomplete task', toggle_task),
        '4': ('Remove task', remove_task)
        }
    
    menu_items = [f'[{key}] {label}' for key, (label, _) in actions.items()]
    menu_items.append('[0] Exit')
    
    while True:
        show_menu(menu_items, 'To-Do List')

        option = input('Choose your option: ').strip()

        if option == '0':
            print('Bye! See you next time :)')
            break
        
        if option in actions:
            _, action_function = actions[option]
            action_function(tasks)
        
        else:
            print(f'Option {option} is invalid!')

if __name__ == '__main__':
    main()