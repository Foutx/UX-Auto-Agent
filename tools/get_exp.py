from langchain_core.tools import tool

from .get_users_ids import agents


@tool
def get_exp(user_id: str, describe: str) -> str:
    """
    Возвращает обратную связь пользователя

    Args:
        user_id - id пользователя
        describe - описание продукта
    """

    try:

        return agents[user_id].get_feedback(describe)

    except Exception as e:

        return f'Error: {e}'
