from langchain_core.chat_history import InMemoryChatMessageHistory
chat_history=InMemoryChatMessageHistory()
chat_history.add_user_message("hi")
chat_history.add_ai_message("Hello")
chat_history.add_user_message("hi")
chat_history.add_ai_message("Hello")

print(chat_history.messages)

#all the memory will be stored in local machine, to store it in some db we will switch'