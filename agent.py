import os
from typing import TypedDict
from typing_extensions import Annotated
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from langgraph.checkpoint.memory import MemorySaver
from langchain.chat_models import init_chat_model
from langgraph.prebuilt import ToolNode, tools_condition
from tools import open_apps, check_system_storage
from config import config

#Initialize memory component
memory = MemorySaver()

#List of tools to be used by the agent
tools = [open_apps,check_system_storage]

#Intitialize chat model
llm = init_chat_model(config.MODEL_NAME, api_key=config.API_KEY)
llm_with_tools = llm.bind_tools(tools=tools)

#Define the base agent state
class BaseAgentState(TypedDict):
    messages: Annotated[list, add_messages]


#Entry node for the agent
def bot(state: BaseAgentState) -> BaseAgentState:
    return {'messages':[llm_with_tools.invoke(state['messages'])]}

#Manage system storage node
def manage_storage(state: BaseAgentState) -> BaseAgentState:
    pass


#Construct the state graph
builder = StateGraph(BaseAgentState)
builder.add_node("bot", bot)
builder.add_node("tools", ToolNode(tools=tools))
builder.add_edge(START,"bot")
builder.add_conditional_edges("bot",tools_condition)
builder.add_edge("tools","bot")

graph = builder.compile(checkpointer=memory)