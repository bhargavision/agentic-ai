from typing import TypedDict, Optional, List


class CustomerSupportState(TypedDict):
    customer_name: Optional[str]

    query: str

    department: Optional[str]

    retrieved_context: Optional[str]

    approval_required: bool

    approval_status: Optional[str]

    conversation_history: List[str]

    final_response: Optional[str]