from rich import print
from rich.panel import Panel
from rich.console import Group

def show_menu(menu:str, name:str)->None:
    content = '\n'.join(menu)
    
    panel = Panel(content, title=name, expand=False)
    print(panel)