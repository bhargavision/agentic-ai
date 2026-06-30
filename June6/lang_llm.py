from langchain_ollama import ChatOllama
llm=ChatOllama(model="gemma3:4b")
response=llm.invoke("What is ai?")
print(type(response))