def retrieve_context(query):

    query = query.lower()

    if "pricing" in query or "plan" in query:
        return "Basic: $10, Pro: $25, Enterprise: custom pricing."

    if "password" in query:
        return "Reset password via login page → Forgot Password."

    if "crash" in query:
        return "Check logs, update app, reinstall if needed."

    if "refund" in query:
        return "Refunds require human approval before processing."

    return "No relevant document found."