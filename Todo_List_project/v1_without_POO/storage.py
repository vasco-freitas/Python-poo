"""
r: leitura
w: escrita ( subscreve o conteúdo existente)
a: anexa ao final do arquivo
r+: leitura e escrita
"""

from json import dump, load, JSONDecodeError
from pathlib import Path

DATA_FILE = Path(__file__).parent / 'data' / 'tasks.json'


def save_tasks(tasks:list) -> None:
    """Recebe e guarda uma lista no ficheiro JSON."""
    
    try:
        DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
        
        with open (DATA_FILE, 'w', encoding='utf-8') as file:
            dump(tasks, file, indent=4, ensure_ascii=False)
            
    except OSError as error:
        print(f'Error saving tasks: {error}')
        

def load_tasks() -> list:
    """Lê e retorn a lista do ficheiro 'tasks.json'!"""
    
    if not DATA_FILE.exists():
        return []
    
    try:
        with open (DATA_FILE, "r", encoding='utf-8') as file:
            view_tasks = load(file)
            return view_tasks
    except (OSError, JSONDecodeError) as error: 
        print(f'Error loading tasks: {error}')
        return