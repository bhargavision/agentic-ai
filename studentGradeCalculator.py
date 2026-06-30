'''
deactivate

python -m venv college-agent
source college-agent/bin/activate

pip install langchain==0.2.16
pip install langchain-community
pip install langchain-ollama

'''

from langchain.tools import tool
from langchain_ollama import ChatOllama

from langchain.agents import (
    AgentExecutor,
    create_tool_calling_agent
)

from langchain_core.prompts import ChatPromptTemplate


# ==================================================
# TOOLS
# ==================================================

@tool
def attendance_calculator(
    total_classes: int,
    attended_classes: int
) -> str:
    """
    Calculate attendance percentage and exam eligibility.
    """

    percentage = (
        attended_classes / total_classes
    ) * 100

    status = (
        "Eligible for Exam"
        if percentage >= 75
        else "Not Eligible for Exam"
    )

    return (
        f"Attendance: {percentage:.2f}%\n"
        f"Status: {status}"
    )


@tool
def result_calculator(
    mark1: int,
    mark2: int,
    mark3: int,
    mark4: int,
    mark5: int
) -> str:
    """
    Calculate average marks, grade and pass/fail.
    """

    avg = (
        mark1 +
        mark2 +
        mark3 +
        mark4 +
        mark5
    ) / 5

    if avg >= 90:
        grade = "A"
    elif avg >= 75:
        grade = "B"
    elif avg >= 60:
        grade = "C"
    else:
        grade = "D"

    status = (
        "Pass"
        if avg >= 50
        else "Fail"
    )

    return (
        f"Average: {avg:.2f}\n"
        f"Grade: {grade}\n"
        f"Result: {status}"
    )


@tool
def fee_balance_calculator(
    total_fee: float,
    amount_paid: float
) -> str:
    """
    Calculate pending course fee.
    """

    pending = total_fee - amount_paid

    return f"Pending Fee: ₹{pending:.2f}"


@tool
def library_fine_calculator(
    delayed_days: int
) -> str:
    """
    Calculate library fine.
    """

    fine = delayed_days * 5

    return f"Library Fine: ₹{fine}"


@tool
def hostel_fee_calculator(
    monthly_fee: float,
    months_stayed: int
) -> str:
    """
    Calculate hostel fee.
    """

    total = monthly_fee * months_stayed

    return f"Hostel Fee: ₹{total:.2f}"


# ==================================================
# BONUS TOOL
# ==================================================

students = {
    "101": {
        "name": "Rahul",
        "branch": "CSE",
        "year": 3
    },
    "102": {
        "name": "Ananya",
        "branch": "ECE",
        "year": 2
    },
    "103": {
        "name": "Arjun",
        "branch": "IT",
        "year": 4
    }
}


@tool
def student_information(student_id: str) -> str:
    """
    Get student details by student ID.
    """

    if student_id in students:
        return str(students[student_id])

    return "Student not found"


# ==================================================
# MODEL
# ==================================================

llm = ChatOllama(
    model="gemma3:4b",
    temperature=0
)

# ==================================================
# TOOL LIST
# ==================================================

tools = [
    attendance_calculator,
    result_calculator,
    fee_balance_calculator,
    library_fine_calculator,
    hostel_fee_calculator,
    student_information
]

# ==================================================
# PROMPT
# ==================================================

prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
            You are a College Assistant.

            Use tools whenever required.

            If multiple calculations are requested,
            call multiple tools and provide a
            consolidated response.
            """
        ),
        ("human", "{input}"),
        ("placeholder", "{agent_scratchpad}")
    ]
)

# ==================================================
# AGENT
# ==================================================

agent = create_tool_calling_agent(
    llm=llm,
    tools=tools,
    prompt=prompt
)

agent_executor = AgentExecutor(
    agent=agent,
    tools=tools,
    verbose=True
)

# ==================================================
# CHAT LOOP
# ==================================================

print("=" * 50)
print("COLLEGE ASSISTANT")
print("=" * 50)

while True:

    query = input("\nYou: ")

    if query.lower() == "exit":
        break

    result = agent_executor.invoke(
        {
            "input": query
        }
    )

    print("\nAssistant:")
    print(result["output"])