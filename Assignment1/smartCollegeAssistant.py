from typing import Dict

from pydantic import BaseModel, Field

from langchain.tools import tool
from langchain_core.prompts import ChatPromptTemplate
from langchain_classic.agents import (
    AgentExecutor,
    create_tool_calling_agent,
)
from langchain_ollama import ChatOllama

 
llm = ChatOllama(
    model="llama3.2",   
    temperature=0,
)

 
class AttendanceInput(BaseModel):
    total_classes: int = Field(
        description="Total number of classes conducted"
    )
    attended_classes: int = Field(
        description="Number of classes attended by the student"
    )


class ResultInput(BaseModel):
    subject1: float = Field(description="Marks of subject 1")
    subject2: float = Field(description="Marks of subject 2")
    subject3: float = Field(description="Marks of subject 3")
    subject4: float = Field(description="Marks of subject 4")
    subject5: float = Field(description="Marks of subject 5")


class FeeInput(BaseModel):
    total_course_fee: float = Field(
        description="Total course fee"
    )
    amount_paid: float = Field(
        description="Amount already paid"
    )


class LibraryInput(BaseModel):
    delayed_days: int = Field(
        description="Number of days the book was returned late"
    )


class HostelInput(BaseModel):
    monthly_fee: float = Field(
        description="Monthly hostel fee"
    )
    months_stayed: int = Field(
        description="Number of months stayed"
    )


class StudentInput(BaseModel):
    student_id: str = Field(
        description="Student ID"
    )

 
# TOOL 1 - ATTENDANCE 
@tool(args_schema=AttendanceInput)
def attendance_calculator(
    total_classes: int,
    attended_classes: int
) -> str:
    """
    Calculate attendance percentage and exam eligibility.
    """

    percentage = (attended_classes / total_classes) * 100

    status = (
        "Eligible for Exam"
        if percentage >= 75
        else "Not Eligible for Exam"
    )

    return (
        f"Attendance Percentage: {percentage:.2f}%\n"
        f"Status: {status}"
    )

 
# TOOL 2 - RESULT 

@tool(args_schema=ResultInput)
def result_calculator(
    subject1: float,
    subject2: float,
    subject3: float,
    subject4: float,
    subject5: float,
) -> str:
    """
    Calculate average marks, grade and pass/fail status.
    """

    average = (
        subject1
        + subject2
        + subject3
        + subject4
        + subject5
    ) / 5

    if average >= 90:
        grade = "A"
    elif average >= 75:
        grade = "B"
    elif average >= 60:
        grade = "C"
    else:
        grade = "D"

    result = "Pass" if average >= 50 else "Fail"

    return (
        f"Average Marks: {average:.2f}\n"
        f"Grade: {grade}\n"
        f"Result: {result}"
    )

 
# TOOL 3 - FEE BALANCE 
@tool(args_schema=FeeInput)
def fee_balance_calculator(
    total_course_fee: float,
    amount_paid: float
) -> str:
    """
    Calculate pending fee amount.
    """

    pending = total_course_fee - amount_paid

    return f"Pending Fee Amount: ₹{pending:.2f}"

 
# TOOL 4 - LIBRARY FINE 
@tool(args_schema=LibraryInput)
def library_fine_calculator(
    delayed_days: int
) -> str:
    """
    Calculate library fine.

    Fine = ₹5 × delayed days
    """

    fine = delayed_days * 5

    return f"Library Fine Amount: ₹{fine}"

 
# TOOL 5 - HOSTEL FEE 
@tool(args_schema=HostelInput)
def hostel_fee_calculator(
    monthly_fee: float,
    months_stayed: int
) -> str:
    """
    Calculate hostel fee.
    """

    total = monthly_fee * months_stayed

    return f"Total Hostel Fee: ₹{total:.2f}"

 
# BONUS TOOL 
students: Dict[str, Dict] = {
    "101": {
        "name": "Rahul",
        "department": "CSE",
        "year": "3rd",
    },
    "102": {
        "name": "Priya",
        "department": "ECE",
        "year": "2nd",
    },
    "103": {
        "name": "Amit",
        "department": "IT",
        "year": "4th",
    },
}


@tool(args_schema=StudentInput)
def student_information(student_id: str) -> str:
    """
    Retrieve student information using student ID.
    """

    if student_id in students:
        student = students[student_id]

        return (
            f"Student ID: {student_id}\n"
            f"Name: {student['name']}\n"
            f"Department: {student['department']}\n"
            f"Year: {student['year']}"
        )

    return "Student not found."

 
# TOOLS 

tools = [
    attendance_calculator,
    result_calculator,
    fee_balance_calculator,
    library_fine_calculator,
    hostel_fee_calculator,
    student_information,
]

 
# PROMPT 

prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
You are an AI College Assistant.

Rules:
- Use tools whenever calculations are required.
- You may call multiple tools for one query.
- Pass arguments exactly as defined.
- Never nest tool arguments.
- Provide clear answers.
"""
        ),
        ("human", "{input}"),
        ("placeholder", "{agent_scratchpad}"),
    ]
)

 
# AGENT 

agent = create_tool_calling_agent(
    llm=llm,
    tools=tools,
    prompt=prompt,
)

agent_executor = AgentExecutor(
    agent=agent,
    tools=tools,
    verbose=True,
)

 
# CHAT LOOP 

print("\n🎓 AI College Assistant Started")
print("Type 'exit' or 'quit' to stop.\n")

while True:
    user_query = input("You: ").strip()

    if user_query.lower() in ["exit", "quit"]:
        print("Goodbye!")
        break

    try:
        response = agent_executor.invoke(
            {"input": user_query}
        )

        print("\nAssistant:")
        print(response["output"])
        print()

    except Exception as e:
        print(f"\nError: {e}\n")