from .retriever import retrieve_context


def rag_node(state):

    context = retrieve_context(
        state["query"]
    )

    state["retrieved_context"] = context

    return state