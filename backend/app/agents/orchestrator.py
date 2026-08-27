from langgraph.graph import StateGraph, END
from typing import TypedDict, Annotated, List, Dict, Any
import operator

class AgentState(TypedDict):
    patient_id: str
    report_data: Dict[str, Any]
    ecg_signal: Any
    extracted_measurements: List[Dict[str, Any]]
    ecg_findings: Dict[str, Any]
    lab_findings: Dict[str, Any]
    trend_findings: Dict[str, Any]
    risk_assessment: Dict[str, Any]
    rag_evidence: str
    recommended_actions: List[str]
    needs_review: bool

def run_report_agent(state: AgentState):
    # Dummy logic
    state["extracted_measurements"] = [{"name": "Glucose", "value": 110}]
    return state

def run_ecg_agent(state: AgentState):
    state["ecg_findings"] = {"prediction": "NORM"}
    return state

def run_lab_agent(state: AgentState):
    state["lab_findings"] = {"flags": ["Glucose High"]}
    return state

def run_trend_agent(state: AgentState):
    state["trend_findings"] = {"significant": False}
    return state

def run_risk_agent(state: AgentState):
    state["risk_assessment"] = {"level": "moderate"}
    return state

def run_action_agent(state: AgentState):
    state["recommended_actions"] = ["Schedule follow-up"]
    state["needs_review"] = True
    return state

def should_review(state: AgentState):
    if state.get("needs_review"):
        return "doctor_review"
    return END

def run_doctor_review(state: AgentState):
    # This is a human-in-the-loop node, usually pauses execution
    return state

# Build graph
workflow = StateGraph(AgentState)
workflow.add_node("report_agent", run_report_agent)
workflow.add_node("ecg_agent", run_ecg_agent)
workflow.add_node("lab_agent", run_lab_agent)
workflow.add_node("trend_agent", run_trend_agent)
workflow.add_node("risk_agent", run_risk_agent)
workflow.add_node("action_agent", run_action_agent)
workflow.add_node("doctor_review", run_doctor_review)

workflow.set_entry_point("report_agent")
workflow.add_edge("report_agent", "ecg_agent")
workflow.add_edge("ecg_agent", "lab_agent")
workflow.add_edge("lab_agent", "trend_agent")
workflow.add_edge("trend_agent", "risk_agent")
workflow.add_edge("risk_agent", "action_agent")
workflow.add_conditional_edges(
    "action_agent",
    should_review,
    {
        "doctor_review": "doctor_review",
        END: END
    }
)
workflow.add_edge("doctor_review", END)

orchestrator_app = workflow.compile()
