from dotenv import load_dotenv
from langgraph.checkpoint.memory import InMemorySaver

from langchain.chat_models import init_chat_model
from langgraph.graph import MessagesState, StateGraph, START, END
from uuid import uuid4

load_dotenv()


llm = init_chat_model('openai:gpt-6.1-terra')

def prompt_llm(state: MessagesState):
    response = llm.invoke(state['messages'])
    return {'messages': [response]}


graph_builder = StateGraph(MessagesState)

graph_builder.add_node("prompt_llm", prompt_llm)

graph_builder.add_edge(START, "prompt_llm")
graph_builder.add_edge("prompt_llm", END)

checkpointer = InMemorySaver()
config = {'configurable': {'thread_id': uuid4()}}

graph = graph_builder.compile(checkpointer = checkpointer)


while True:
    user_message = input('Enter message:')
    agent_response = graph.invoke({'messages': [{'role': 'user', 'content': user_message}]}, config=config)
    print(agent_response)