from typing import TypedDict
from langgraph.graph import StateGraph, END

# Define State
class SupportState(TypedDict):
    query: str
    intent: str
    response: str


# Node 1 - Detect Intent
def detect_intent(state: SupportState):
    query = state["query"]

    if "track" in query.lower():
        intent = "track"
    elif "refund" in query.lower():
        intent = "refund"
    elif "cancel" in query.lower():
        intent = "cancel"
    else:
        intent = "unknown"

    return {
        "intent": intent
    }


# Routing Function
def route(state: SupportState):
    return state["intent"]


# Track Order Node
def track_order(state: SupportState):
    return {
        "response": "Your order has been shipped and will arrive tomorrow."
    }


# Refund Order Node
def refund_order(state: SupportState):
    return {
        "response": "Your refund request has been initiated successfully."
    }


# Cancel Order Node
def cancel_order(state: SupportState):
    return {
        "response": "Your order has been cancelled successfully."
    }


# Unknown Intent Node
def unknown_order(state: SupportState):
    return {
        "response": "Sorry, I can only help with tracking, refund, or cancellation requests."
    }


# Workflow
builder = StateGraph(SupportState)

# Add Nodes
builder.add_node("detect_intent", detect_intent)
builder.add_node("track_order", track_order)
builder.add_node("refund_order", refund_order)
builder.add_node("cancel_order", cancel_order)
builder.add_node("unknown_order", unknown_order)

# Entry Point
builder.set_entry_point("detect_intent")

# Conditional Routing
builder.add_conditional_edges(
    "detect_intent",
    route,
    {
        "track": "track_order",
        "refund": "refund_order",
        "cancel": "cancel_order",
        "unknown": "unknown_order"
    }
)

# End Edges
builder.add_edge("track_order", END)
builder.add_edge("refund_order", END)
builder.add_edge("cancel_order", END)
builder.add_edge("unknown_order", END)

# Compile Graph
graph = builder.compile()

# Test
result = graph.invoke({
    "query": "Please cancel my order"
})

print("\nCustomer Support Response")
print("-" * 30)

for key, value in result.items():
    print(f"{key}: {value}")