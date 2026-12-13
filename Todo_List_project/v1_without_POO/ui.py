from rich import print
from rich.panel import Panel


def show_menu(menu:list[str], name:str)->None:
    content = '\n'.join(menu)
    
    panel = Panel(content, title=name, expand=False)
    print(panel)