from langgraph.graph import StateGraph
from langgraph.graph import END

from src.agents.intent_classifier import classify_intent

from src.agents.sales_agent import sales_agent
from src.agents.technical_agent import technical_agent
from src.agents.billing_agent import billing_agent
from src.agents.account_agent import account_agent

from src.agents.approval_agent import approval_agent
from src.agents.supervisor_agent import supervisor_agent

from src.agents.memory_agent import memory_agent
from src.rag.rag_pipeline import rag_node

from src.graph.routing import route_department
from src.graph.state import CustomerSupportState


builder = StateGraph(CustomerSupportState)

builder.add_node("intent_classifier", classify_intent)

builder.add_node("rag", rag_node)

builder.add_node(
    "sales",
    sales_agent
)

builder.add_node(
    "technical",
    technical_agent
)

builder.add_node(
    "billing",
    billing_agent
)

builder.add_node(
    "account",
    account_agent
)

builder.add_node(
    "approval",
    approval_agent
)

builder.add_node(
    "supervisor",
    supervisor_agent
)

builder.add_node(
    "memory",
    memory_agent
)

builder.set_entry_point(
    "intent_classifier"
)

builder.add_edge(
    "intent_classifier",
    "rag"
)

builder.add_conditional_edges(
    "rag",
    route_department,
    {
        "sales": "sales",
        "technical": "technical",
        "billing": "billing",
        "account": "account",
        "memory": "memory",
    }
)


builder.add_edge(
    "sales",
    "supervisor"
)

builder.add_edge(
    "technical",
    "supervisor"
)

builder.add_edge(
    "billing",
    "approval"
)

builder.add_edge(
    "account",
    "approval"
)

builder.add_edge(
    "approval",
    "supervisor"
)

builder.add_edge(
    "memory",
    "supervisor"
)

builder.add_edge(
    "supervisor",
    END
)

graph = builder.compile()
