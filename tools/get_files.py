import os

from langchain_core.tools import tool


SKIP_DIRS = {".git", "node_modules", "venv", ".venv", "__pycache__"}


@tool
def get_files(path: str) -> str:
    """
    Возвращает список всех файлов в директории и её подкаталогах

    Args:
        path - путь до директории проекта
    """

    try:

        files = []

        for root, dirs, filenames in os.walk(path):

            dirs[:] = [d for d in dirs if d not in SKIP_DIRS]

            for filename in filenames:
                
                files.append(os.path.join(root, filename))

        return "\n".join(files)

    except Exception as e:

        return f'Error: {e}'
