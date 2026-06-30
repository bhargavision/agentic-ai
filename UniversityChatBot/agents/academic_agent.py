from langchain_core.messages import AIMessage 
from utils.llm import llim
from knowledge_base.academic_kb import ACADEMIC_KB

def academic_agent(state):
    question=state["messages"][-1].content
    context="\n".join(academic_kb.values())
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
