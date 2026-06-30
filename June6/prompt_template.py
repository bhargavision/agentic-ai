""" from langchain_core.prompts import ChatPromptTemplate
prompt = ChatPromptTemplate.from_messages([
      ('system','You are an expert {domain} enginer. Be consice.'),
      ('human','Explain {topic} with a real world example')
])
formatted=prompt.format_messages(
      domain='AI',
      topic='ReAct sgent pattern'
)
for msg in formatted:
      print(f'[{msg.type.upper()}] {msg.content}') """

from langchain_core.prompts import ChatPromptTemplate
from langchain_ollama import ChatOllama

llm=ChatOllama(model="gemma3:4b")
prompt = ChatPromptTemplate.from_messages([
      ('system','You are an expert {domain} enginer. Be consice.'),
      ('human','Explain {topic} with a real world example')
])

chain=prompt | llm
result=chain.invoke({'domain':'AI', 'topic':'ReAct agent pattern'})
print(result.content)
