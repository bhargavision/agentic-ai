from typing import TypedDict
from langgraph.graph import StateGraph, END


# State Creation
class HRState(TypedDict):
    candidate_name: str
    resume_text: str
    screening_result: str
    skill_score: int
    interview_result: str
    final_decision: str


# Resume Agent
def resume_agent(state: HRState):
    text = state["resume_text"].lower()

    if "python" in text or "java" in text:
        result = "Selected"
    elif "sql" in text:
        result = "Hold"
    else:
        result = "Rejected"

    return {
        "screening_result": result
    }


# Router Function
def screening_router(state: HRState):
    result = state["screening_result"]

    if result == "Selected":
        return "selected"
    elif result == "Hold":
        return "hold"
    else:
        return "rejected"


# Skill Agent
def skill_agent(state: HRState):
      text=state["resume_text"].lower()
      if "python" in text:
            score=90
      elif "java" in text:
            score=85
      else:
            score=75

      return {
            "skill_score": score
      }


# Interview Agent
def interview_agent(state: HRState):
    return {
        "interview_result": "Strong Communication"
    }


# Decision Agent
def decision_agent(state: HRState):

    # Candidate came through Selected path
    if "skill_score" in state:
        score = state["skill_score"]

        if score >= 80:
            decision = "Hired"
        else:
            decision = "Rejected"

    # Candidate came through Hold path
    else:
        decision = "Consider"

    return {
        "final_decision": decision
    }


# Workflow Creation
builder = StateGraph(HRState)

# Add Nodes
builder.add_node("resume_agent", resume_agent)
builder.add_node("skill_agent", skill_agent)
builder.add_node("interview_agent", interview_agent)
builder.add_node("decision_agent", decision_agent)

# Entry Point
builder.set_entry_point("resume_agent")

# Conditional Routing
builder.add_conditional_edges(
    "resume_agent",
    screening_router,
    {
        "selected": "skill_agent",
        "hold": "interview_agent",
        "rejected": END
    }
)

# Selected Path
builder.add_edge("skill_agent", "interview_agent")

# Common Path
builder.add_edge("interview_agent", "decision_agent")
builder.add_edge("decision_agent", END)

# Compile Graph
graph = builder.compile()

 
 
result = graph.invoke({
    "candidate_name": "Agent",
    "resume_text": "7 years of experience in SQL"
})
print(result)

""" 
in this code, even though i write java, the screening result shows rejected, but other agents still show the skill score and all. so
add a conditional routing, if screening_result is selected, thwn only it will go to the skill_agent,interview and decision agent, else it should say rejected and the flow should be stopped """



""" we add another one: hold. if it is on hold, we go to interview_agent
modify the resume_agent we only have python, we will add java, we will select for java and python, if sql we'll put them on hold.
and for any other skill we will reject
resume has three, selected, hold, reject
select->all agents
hold->interviw, decision
reject->End """