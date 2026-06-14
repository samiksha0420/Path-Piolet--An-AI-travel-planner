import os
import sys
from langchain_core.messages import SystemMessage, HumanMessage
from langchain_groq import ChatGroq
import json

def replanner_node(state):
   
    print(" Replanner Agent")
    feedback = state.get("user_feedback", "")
    
    if not feedback:

        return {"next_node": "end"}
        
    print(f"Analyzing Feedback: {feedback}")
    
    llm = ChatGroq(model="llama-3.1-8b-instant").bind(response_format={"type": "json_object"})
    
    prompt = f"""
    You are an intelligent routing agent for a travel planning system.
    The user has provided the following feedback on their generated itinerary: "{feedback}"
    
    Decide which single component of the system is best suited to handle this feedback.
    Choose exactly ONE of the following options:
    - "destination": If they want to change the destination entirely or search for completely different types of attractions.
    - "itinerary": If they want to change the schedule, swap activities, or change the pacing.
    - "budget": If they explicitly complain about costs or want things to be cheaper/more luxurious.
    - "stay": If they want different hotel/accommodation recommendations.
    - "end": If the feedback is just a compliment or doesn't require any changes.
    
    Respond in strict JSON format like this:
    {{"next_node": "selected_option"}}
    """
    
    try:
        response = llm.invoke([HumanMessage(content=prompt)])
        result = json.loads(response.content)
        next_node = result.get("next_node", "end").lower()
    except Exception as e:
        print(f"Replanner routing failed: {e}")
        next_node = "itinerary" # Safe fallback
        
    
    return {"next_node": next_node, "user_feedback": "", "active_feedback": feedback}
