from src.utils.llm import llm

def sales_agent(state):

    prompt = f"""
You are a Sales Support Agent.

Use this context:
{state.get("retrieved_context")}

Customer query:
{state["query"]}

Give a helpful response.
"""

    response = llm.invoke(prompt)

    state["final_response"] = response.content
    return state