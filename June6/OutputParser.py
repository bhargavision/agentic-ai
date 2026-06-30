""" from langchain_ollama import ChatOllama
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser
 
llm = ChatOllama(
    model="gemma3:4b",temperature=0
)
 
parser=JsonOutputParser()
 
prompt = PromptTemplate(
    template="""
Generate details of an employee.
 
{format_instructions}
""",
    input_variables=[],
    partial_variables={
        "format_instructions": parser.get_format_instructions()
    }
)
 
chain = prompt | llm | parser
 
result = chain.invoke({})
print(result) """

#without chain
from langchain_ollama import ChatOllama
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser
 
llm = ChatOllama(
    model="gemma3:4b",temperature=0
)
 
parser=JsonOutputParser()
 
prompt = PromptTemplate(
    template="""
Generate details of an employee.
 
{format_instructions}
""",
    input_variables=[],
    partial_variables={
        "format_instructions": parser.get_format_instructions()
    }
)
formatted_prompt=prompt.format()
llm_response=llm.invoke(formatted_prompt)
parsed_response=parser.invoke(llm_response)

#chain = prompt | llm | parser
 
result = chain.invoke({})
print(result)