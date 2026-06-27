from langchain_core.tools import tool

import create_agents


agents = create_agents.create_agents()


@tool
def get_users_ids() -> str:
    """
    Возвращает список id всех доступных пользователей, разделенных запятой
    """

    return ",".join(agents.keys())
