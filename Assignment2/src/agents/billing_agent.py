from src.utils.llm import llm

def billing_agent(state):

    prompt = f"""
You are Billing Support.

Context:
{state.get("retrieved_context")}

Query:
{state["query"]}

If it's refund-related, mention it requires approval.
"""

    response = llm.invoke(prompt)

    state["final_response"] = response.content
    return state