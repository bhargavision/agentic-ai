from langchain_core.messages import AIMessage 
from utils.llm import llim
from knowledge_base.hostel_kb import HOSTEL_KB

def hostel_agent(state):
    question=state["messages"][-1].content
    context="\n".join(hostel_kb.values())
    result=llm.invoke(
            f"""
            Context:{context}
            Question:{question}
        """
        )
    return {
            **state,
            "messages":[
                AIMessage(content=result.content)
            ]
        }
