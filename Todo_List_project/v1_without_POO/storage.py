"""
r: leitura
w: escrita ( subscreve o conteúdo existente)
a: anexa ao final do arquivo
r+: leitura e escrita
"""

from json import dump, load, JSONDecodeError
from pathlib import Path

DATA_FILE = Path(__file__).parent / 'data' / 'tasks.json'


def save_tasks(tasks:list, file_path: Path = DATA_FILE) -> None:
    """Recebe e guarda uma lista no ficheiro JSON."""
    
    try:
        file_path.parent.mkdir(parents=True, exist_ok=True)
        
        with open (file_path, 'w', encoding='utf-8') as file:
            dump(tasks, file, indent=4, ensure_ascii=False)
            
    except OSError as error:
        print(f'Error saving tasks: {error}')
        

def load_tasks(file_path: Path = DATA_FILE) -> list:
    """Lê e retorn a lista do ficheiro 'tasks.json'!"""
    
    if not file_path.exists():
        return []
    
    try:
        with open (file_path, "r", encoding='utf-8') as file:
            view_tasks = load(file)
            return view_tasks if isinstance(view_tasks, list) else []
    except (OSError, JSONDecodeError) as error: 
        print(f'Error loading tasks: {error}')
        return []