from src.utils.llm import llm

def technical_agent(state):

    prompt = f"""
You are Technical Support.

Context:
{state.get("retrieved_context")}

Query:
{state["query"]}

Give troubleshooting steps.
"""

    response = llm.invoke(prompt)

    state["final_response"] = response.content
    return state