from src.memory.sqlite_memory import get_last_issue


def memory_agent(state):
    customer = state["customer_name"]

    previous_issue = get_last_issue(customer)

    state["final_response"] = (
        f"Your previous support issue was:\n\n{previous_issue}"
    )

    return state
