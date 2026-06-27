import json

from agents.user_exp import UserExp


def create_agents(path: str = "users.json") -> dict:

    with open(path) as f:
        
        users = json.load(f)
    
    return {id: UserExp(**cfg) for id, cfg in users.items()}