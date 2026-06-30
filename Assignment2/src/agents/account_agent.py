from src.utils.llm import llm

def account_agent(state):

    prompt = f"""
You are Account Support.

Context:
{state.get("retrieved_context")}

Query:
{state["query"]}

Help the user with account issues.
"""

    response = llm.invoke(prompt)

    state["final_response"] = response.content
    return state