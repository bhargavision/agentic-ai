from src.graph.workflow import graph
from src.memory.sqlite_memory import init_db, save_conversation


def run_chat():
    init_db()

    customer_name = input("Customer Name: ")

    while True:
        query = input("\nCustomer Query: ")

        if query.lower().strip() == "exit":
            print("\nExiting system. Goodbye!")
            break

        state = {
            "customer_name": customer_name,
            "query": query,
            "department": None,
            "retrieved_context": "",
            "approval_required": False,
            "approval_status": None,
            "conversation_history": [],
            "final_response": ""
        }

        result = graph.invoke(state)

        response = result["final_response"]

        print("\n===== RESPONSE =====")
        print(response)
        print("====================\n")

        # Save to SQLite memory
        save_conversation(customer_name, query, response)


if __name__ == "__main__":
    run_chat()