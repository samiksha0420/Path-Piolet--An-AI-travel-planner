from typing import TypedDict, Annotated, Sequence
from langgraph.graph import StateGraph, END
import os
import sys

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from agents.destination_agent import destination_node
from agents.itinerary_agent import itinerary_node
from agents.budget_agent import budget_node
from agents.stay_agent import stay_node
from agents.weather_agent import weather_node
from agents.transport_agent import transport_node
from agents.replanner import replanner_node


class AgentState(TypedDict):
    destination: str
    days: int
    start_date: str
    end_date: str
    budget: float
    preferences: list[str]
    

    attractions: str
    weather_warnings: str
    itinerary: str
    hotels: str
    transport_info: str
    user_feedback: str
    active_feedback: str
    next_node: str

def route_start(state: AgentState):
    
    if state.get("user_feedback"):
        return "replanner"
    return "destination"

def route_from_replanner(state: AgentState):
   
    next_node = state.get("next_node", "end").lower()
    
    valid_nodes = ["destination", "weather", "itinerary", "budget", "stay", "transport"]
    if next_node in valid_nodes:
        return next_node
    return END

def create_planner_graph():
   
    workflow = StateGraph(AgentState)
    
  
    workflow.add_node("destination", destination_node)
    workflow.add_node("weather", weather_node)
    workflow.add_node("itinerary", itinerary_node)
    workflow.add_node("budget", budget_node)
    workflow.add_node("stay", stay_node)
    workflow.add_node("transport", transport_node)
    workflow.add_node("replanner", replanner_node)
    
  
    workflow.set_conditional_entry_point(
        route_start,
        {
            "replanner": "replanner",
            "destination": "destination"
        }
    )
    
    
    workflow.add_edge("destination", "weather")
    workflow.add_edge("weather", "itinerary")
    workflow.add_edge("itinerary", "budget")
    workflow.add_edge("budget", "stay")
    workflow.add_edge("stay", "transport")
    workflow.add_edge("transport", "replanner")
    
    
    workflow.add_conditional_edges(
        "replanner",
        route_from_replanner,
        {
            "destination": "destination",
            "weather": "weather",
            "itinerary": "itinerary",
            "budget": "budget",
            "stay": "stay",
            "transport": "transport",
            END: END
        }
    )
    
    return workflow.compile()
