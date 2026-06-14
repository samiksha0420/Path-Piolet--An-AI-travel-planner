from langchain_core.messages import SystemMessage, HumanMessage
from langchain_groq import ChatGroq
import os
import sys


sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from tools.places_api import get_attractions

def destination_node(state):
    
    print("Destination Research Agent")
    destination = state.get("destination", "")
    interests = state.get("preferences", [])
    
    raw_attractions = get_attractions(destination, interests)

    llm = ChatGroq(model="llama-3.1-8b-instant") 
    
    prompt = f"""
    You are an expert travel researcher. Based on the following search results about {destination} 
    and the user's interests: {interests}, provide a clean, structured list of the top 5-10 attractions 
    or points of interest (POIs).
    
    Search Results:
    {raw_attractions}
    
    Return just the list, with brief descriptions for each.
    """
    
    response = llm.invoke([HumanMessage(content=prompt)])
    
    return {"attractions": response.content}
