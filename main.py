from dotenv import load_dotenv

load_dotenv()

import sqlite3

from fastapi import FastAPI

from pydantic import BaseModel

from langchain_core.messages import HumanMessage, AIMessage, ToolMessage

from langgraph.checkpoint.sqlite import SqliteSaver

from agents.main_agent import create_agent


app = FastAPI()

conn = sqlite3.connect("checkpoints.sqlite", check_same_thread=False)
memory = SqliteSaver(conn)

agent = create_agent(memory)


@app.get('/')
def root():

    return {'message': 'UX Agent | v 0.1'}


class ChatRequest(BaseModel):
    message: str


@app.post('/chat/{thread_id}')
def chat(thread_id: str, request: ChatRequest):

    config = {"configurable": {"thread_id": thread_id}}

    result = agent.invoke(
        {"messages": [HumanMessage(content=request.message)]},
        config=config,
    )

    return {"result": result["messages"][-1].content}


def get_messages(thread_id: str):

    config = {"configurable": {"thread_id": thread_id}}

    checkpoint_tuple = memory.get_tuple(config)

    if checkpoint_tuple is None:
        return []

    return checkpoint_tuple.checkpoint["channel_values"].get("messages", [])


@app.get('/chat/{thread_id}/history')
def get_history(thread_id: str):

    history = []

    for m in get_messages(thread_id):

        item = {"type": type(m).__name__, "content": m.content}

        if isinstance(m, AIMessage) and m.tool_calls:
            
            item["tool_calls"] = [{"name": tc["name"], "args": tc["args"]} for tc in m.tool_calls]

        if isinstance(m, ToolMessage):
            
            item["tool_name"] = m.name

        history.append(item)

    return {"history": history}


@app.get('/chat/{thread_id}/tools')
def get_tools(thread_id: str):

    calls = {}

    for m in get_messages(thread_id):

        if isinstance(m, AIMessage) and m.tool_calls:

            for tc in m.tool_calls:

                calls[tc["id"]] = {"tool": tc["name"], "args": tc["args"], "result": None}

        elif isinstance(m, ToolMessage) and m.tool_call_id in calls:
            
            calls[m.tool_call_id]["result"] = m.content

    return {"tools": list(calls.values())}
