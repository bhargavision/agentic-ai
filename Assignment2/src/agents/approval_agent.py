def approval_agent(state):

    if state["approval_required"]:

        print("\n===== HUMAN APPROVAL REQUIRED =====")
        print(state["query"])

        decision = input(
            "Approve? (yes/no): "
        )

        state["approval_status"] = decision

    else:
        state["approval_status"] = "approved"

    return state