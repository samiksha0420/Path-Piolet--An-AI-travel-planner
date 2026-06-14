from langchain_core.messages import SystemMessage, HumanMessage
from langchain_groq import ChatGroq

def transport_node(state):
   
    print("Transport Agent")
    destination = state.get("destination", "")
    itinerary = state.get("itinerary", "")
    
    llm = ChatGroq(model="llama-3.1-8b-instant")
    
    prompt = f"""
    You are an expert local transport planner in {destination}. Look at the following itinerary:
    
    {itinerary}
    
    Provide a brief, practical summary of the best modes of transportation (e.g., walk, metro, taxi) 
    to get between the specific locations mentioned in this itinerary. Mention average travel times if possible.
    Do not rewrite the whole itinerary, just provide the transport advice.
    """
    
    response = llm.invoke([HumanMessage(content=prompt)])
    
    return {"transport_info": "### Transport Guide\n" + response.content}
