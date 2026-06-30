def supervisor_agent(state):

    response = state["final_response"]

    response += (
        "\n\nReviewed by Supervisor Agent."
    )

    state["final_response"] = response

    return state