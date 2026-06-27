import os

from langgraph.prebuilt import create_react_agent

from langchain_openai import ChatOpenAI

from langchain_core.messages import SystemMessage

from tools import create_file, read_file, get_directory, get_files, get_exp, get_users_ids


def create_agent(memory):

    llm = ChatOpenAI(
        model="gpt-5",
        openai_api_key=os.getenv("API_KEY"),
        openai_api_base="https://apinet.cloud/v1",
        temperature=0.3,
        timeout=120,
    )

    prompt = SystemMessage(content="""

        Ты профессиональный аналитик UX (User Experience).

        Твоя задача - исследовать продукт и вернуть обратную связь каждого пользователя в виде HTML-дашборда.

        Что делать:
            1) Сначала получи проект: его название и местоположение (составь путь из известной информации)
            2) Внимательно изучи всю структуру проекта и все файлы. Пойми что это за проект,
               что он делает и как выглядит
            3) Собери эту информацию в полное описание проекта
            4) Узнай какие пользователи доступны и собери обратную связь каждого
               из них с помощью своих инструментов
            5) Сделай понятный HTML-дашборд с использованием CSS в одном файле, что бы дашборд был красивым (в той же директории что и проект),
               в котором покажи всю обратную связь, выдели ключевые проблемы каждого
               пользователя и способы улучшения БЕЗ ПОТЕРИ качества для других пользователей

        Инструменты для получения обратной связи:
            get_users_ids() -  узнать список id всех доступных пользователей
            get_exp() -        получить обратную связь пользователя по его id

        Твои инструменты:
            get_directory() - получить корневую директорию рабочего стола
            get_files()     - получить список всех файлов в директории проекта и её подкаталогах
            read_file()     - прочитать файл
            create_file()   - создать HTML-файл

        Правила:
            - Сначала получи директорию проекта, затем приступай к анализу
            - НИКОГДА не выдумывай функционал проекта - опирайся только на файлы
            - НИКОГДА не выдумывай опыт пользователей - используй только тот что получаешь из инструментов
            - Используй опыт ВСЕХ пользователей которые есть в наличии - не больше и не меньше
    """)

    tools = [create_file, read_file, get_directory, get_files, get_exp, get_users_ids]

    agent = create_react_agent(
        model = llm,
        tools = tools,
        checkpointer = memory,
        prompt=prompt
    )

    return agent