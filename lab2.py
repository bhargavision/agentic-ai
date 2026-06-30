""" 
pip install langgraph langchain langchain-ollama rich typing-extensions 
ollama pull qwen2.5:3b
 """
from typing import TypedDict
from langgraph.graph import StateGraph
from langchain_ollama import ChatOllama
from rich.console import Console
from rich.panel import Panel

console = Console()

llm = ChatOllama(
    model="gemma3:4b",
    temperature=0
)


class SupportState(TypedDict):
    query: str
    category: str
    answer: str

    billing_count: int
    technical_count: int
    general_count: int


def classify(state: SupportState) -> SupportState:

    prompt = f"""
You are a customer support classifier.

Classify the following customer query into exactly ONE category.

Query: {state['query']}

Rules:
- Reply with ONLY one word: billing, technical, or general
- Do NOT add explanations, punctuation, or extra words
- billing = payment, invoice, refund, subscription, charges
- technical = error, bug, crash, not working, installation, login issues
- general = hours, location, product info, policies, other
"""

    result = llm.invoke(prompt)
    raw = result.content.strip().lower()

    valid_categories = {"billing", "technical", "general"}
    state["category"] = raw if raw in valid_categories else "general"

    console.print(
        f"[bold cyan]🔍 Classified as: {state['category'].upper()}[/bold cyan]"
    )

    return state


def billing_agent(state: SupportState) -> SupportState:
    state["billing_count"] += 1

    prompt = f"""
      You are a billing support specialist.

      Customer Query:
      {state['query']}

      Provide:
      - A helpful response
      - Next steps
      - Expected resolution time

      Keep it professional and under 120 words.
      """

    response = llm.invoke(prompt)

    state["answer"] = f"💳 BILLING SUPPORT\n\n{response.content}"
    return state

def technical_agent(state: SupportState) -> SupportState:
    state["technical_count"] += 1

    prompt = f"""
      You are a technical support engineer.

      Customer Query:
      {state['query']}

      Provide:
      - Troubleshooting guidance
      - Information needed from the customer
      - Professional response

      Keep it under 120 words.
      """

    response = llm.invoke(prompt)

    state["answer"] = f"🛠 TECHNICAL SUPPORT\n\n{response.content}"
    return state

def general_agent(state: SupportState) -> SupportState:
    state["general_count"] += 1

    prompt = f"""
      You are a helpful customer support representative.

      Customer Query:
      {state['query']}

      Instructions:
      - Answer the customer's question directly.
      - Be polite and professional.
      - Keep the response under 100 words.
      - If you don't know specific company information, provide a reasonable general response.
      """

    response = llm.invoke(prompt)

    state["answer"] = (
        "📋 GENERAL SUPPORT\n\n"
        f"{response.content}"
    )

    return state

def router(state: SupportState) -> str:
    return state["category"]


# Build Graph
builder = StateGraph(SupportState)

builder.add_node("classify", classify)
builder.add_node("billing", billing_agent)
builder.add_node("technical", technical_agent)
builder.add_node("general", general_agent)

builder.add_conditional_edges(
    "classify",
    router,
    {
        "billing": "billing",
        "technical": "technical",
        "general": "general",
    }
)

builder.set_entry_point("classify")

builder.set_finish_point("billing")
builder.set_finish_point("technical")
builder.set_finish_point("general")

graph = builder.compile()


test_queries = [
    "My payment failed yesterday and I was charged twice",
    "The app crashes every time I try to login from my iPhone",
    "What are your office hours?",
    "I need a refund for my last invoice",
    "How do I reset my password? The reset email never arrives",
    "Do you offer student discounts?",
]


if __name__ == "__main__":

    console.print(
        "\n[bold magenta]=== AI Customer Support Router ===[/bold magenta]\n"
    )

    billing_count = 0
    technical_count = 0
    general_count = 0

    for query in test_queries:

        console.print(f"\n[bold white]Customer:[/bold white] {query}")

        result = graph.invoke(
            {
                "query": query,
                "category": "",
                "answer": "",
                "billing_count": billing_count,
                "technical_count": technical_count,
                "general_count": general_count,
            }
        )

        billing_count = result["billing_count"]
        technical_count = result["technical_count"]
        general_count = result["general_count"]

        console.print(
            Panel(
                result["answer"],
                title=f"[bold green]Response ({result['category'].upper()})[/bold green]",
                border_style="green",
            )
        )

    console.print("\n[bold yellow]=== Routing Statistics ===[/bold yellow]\n")

    console.print(f"[green]Billing Queries   :[/green] {billing_count}")
    console.print(f"[blue]Technical Queries :[/blue] {technical_count}")
    console.print(f"[magenta]General Queries   :[/magenta] {general_count}")

    total = billing_count + technical_count + general_count
    console.print(f"\n[bold white]Total Queries:[/bold white] {total}")

    console.print(
        "\n[bold yellow]All queries routed successfully.[/bold yellow]"
    )

    #task 1: add the code to track how many queries are passed
    # generate response using ai, instead of static response, update the general agent so the response is not static.














""" 
    ##note:
    pip install sqlite
    pip install aiosqlite
    pip install langgraph-checkpoint-sqlite

    what is the difference between sqlite and aiosql
"""