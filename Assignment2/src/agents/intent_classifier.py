def classify_intent(state):
    query = state["query"].lower()

    # Memory recall
    if (
        "previous" in query
        or "last issue" in query
        or "last query" in query
        or "previous issue" in query
        or "previous support" in query
        or "previous query" in query
    ):
        department = "memory"

    # Sales
    elif any(word in query for word in [
        "pricing",
        "price",
        "subscription",
        "plan",
        "product"
    ]):
        department = "sales"

    # Technical
    elif any(word in query for word in [
        "error",
        "crash",
        "login",
        "installation",
        "configure"
    ]):
        department = "technical"

    # Billing
    elif any(word in query for word in [
        "invoice",
        "payment",
        "refund",
        "billing"
    ]):
        department = "billing"

    # Account
    elif any(word in query for word in [
        "password",
        "profile",
        "account",
        "activation",
        "deactivation"
    ]):
        department = "account"

    else:
        # Default fallback instead of "general"
        department = "technical"

    state["department"] = department
    return state
