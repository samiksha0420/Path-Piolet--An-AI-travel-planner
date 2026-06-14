from langchain_core.messages import SystemMessage, HumanMessage
from langchain_groq import ChatGroq

def itinerary_node(state):
   
    print("Itinerary Agent")
    destination = state.get("destination", "")
    days = state.get("days", 1)
    start_date = state.get("start_date", "")
    end_date = state.get("end_date", "")
    attractions = state.get("attractions", "")
    preferences = state.get("preferences", [])
    feedback = state.get("active_feedback", "")
    existing_itinerary = state.get("itinerary", "")
    
    llm = ChatGroq(model="llama-3.3-70b-versatile")
    
    prompt = f"""
    You are an expert travel planner. Create a realistic draft itinerary for a {days}-day trip to {destination}.
    The travel dates are from {start_date} to {end_date}. 
    Please map the itinerary to these specific dates.
    The user is interested in: {preferences}.
    
    Here is a list of researched attractions:
    {attractions}
    """
    
    if feedback and existing_itinerary:
        prompt += f"""
        IMPORTANT: This is a REPLANNING request. The user provided this feedback: "{feedback}"
        Here is the PREVIOUS itinerary:
        {existing_itinerary}
        
        Modify the previous itinerary to explicitly address the user's feedback.
        """
    else:
        prompt += f"""
        Allocate these attractions logically across the days. Don't overpack the days.
        """
        
    prompt += "Format your response as a clear day-by-day markdown list mentioning the actual dates."
    
    response = llm.invoke([HumanMessage(content=prompt)])
    
    return {"itinerary": response.content}
 