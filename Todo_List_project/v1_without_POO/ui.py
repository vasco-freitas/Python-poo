from rich import print
from rich.panel import Panel
from storage import load_tasks


def show_menu(menu:list[str], name:str)->None:
    content = '\n'.join(menu)
    
    panel = Panel(content, title=name, expand=False)
    print(panel)
    
    
def display_tasks(tasks: list) -> list:
    formatted = [f'{index}- {t["Title"]} {"✔" if t["Done"] else " "}'
        for index, t in enumerate(tasks, start=1)
        ]
    
    show_menu(formatted, 'Daily Tasks')