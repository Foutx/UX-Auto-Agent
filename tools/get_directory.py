import os

from langchain_core.tools import tool


@tool
def get_directory():

    """Возвращает путь до рабочего стола пользователя"""
    
    return os.path.join(os.path.expanduser("~"), "Desktop")