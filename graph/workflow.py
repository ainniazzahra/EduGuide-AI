from typing import TypedDict
from langgraph.graph import StateGraph, END

class GraphState(TypedDict):
    task: str

def router(state):

    return state

workflow = StateGraph(GraphState)

workflow.add_node("router", router)

workflow.set_entry_point("router")

workflow.add_edge("router", END)

app_graph = workflow.compile()