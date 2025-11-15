from uuid import uuid4
from agent import graph
from config import config

if __name__ == "__main__":
    chat_config = {
        "thread_id": str(uuid4())
    }
    
    while True:
        human_input = input("User: ")
        if human_input.lower() in ["exit", "quit"]:
            print("Exiting the chat.")
            break
        system_prompt = config.get_prompt("system_prompt", user_query=human_input)
        system_message = {"role":"system","content":f"{system_prompt}"}
        message = {"role":"user","content":f"{human_input}"}
        state = {
            "messages":[system_message, message]
        }
        state = graph.invoke(state, config=chat_config)
        try:
            print(f"Agent: {state['messages'][-1].content[0]['text']}")
        except Exception as e:
            print(f"Agent: {state['messages'][-1].content}")
        