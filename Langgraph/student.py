#13-06
#fulloperations by one agent, the other files, we'll use multiple agents for multiple tasks.
from typing import TypedDict
from langgraph.graph import StateGraph, END

# State creation
class StudentState(TypedDict):
    name: str
    marks: int
    grade: str
    feedback: str
    result: str


# Node 1 - Calculate Grade
def calculate_grade(state: StudentState):
    marks = state["marks"]

    if marks >= 90:
        grade = "A"
    elif marks >= 75:
        grade = "B"
    elif marks >= 60:
        grade = "C"
    else:
        grade = "F"

    return {
        "grade": grade
    }


# Node 2 - Generate Feedback
def generate_feedback(state: StudentState):
    grade = state["grade"]

    feedback_map = {
        "A": "Excellent",
        "B": "Good",
        "C": "Need Improvement",
        "F": "Meet me in the office"
    }

    return {
        "feedback": feedback_map[grade]
    }


# Node 3 - Calculate Result
def result_calculator(state: StudentState):
    marks = state["marks"]

    if marks >= 60:
        result = "PASS"
    else:
        result = "FAIL"

    return {
        "result": result
    }


# Workflow Creation
builder = StateGraph(StudentState)

# Add nodes
builder.add_node("calculate_grade", calculate_grade)
builder.add_node("generate_feedback", generate_feedback)
builder.add_node("result_calculator", result_calculator)

# Set entry point
builder.set_entry_point("calculate_grade")

# Connect nodes
builder.add_edge("calculate_grade", "generate_feedback")
builder.add_edge("generate_feedback", "result_calculator")
builder.add_edge("result_calculator", END)

# Compile graph
graph = builder.compile()

# Invoke graph
result = graph.invoke({
    "name": "Alice",
    "marks": 60
})

# Print results
print("\nStudent Evaluation Result")
print("-" * 30)

for key, value in result.items():
    print(f"{key}: {value}")


