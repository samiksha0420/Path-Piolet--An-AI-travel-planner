from langchain_core.messages import SystemMessage, HumanMessage
from langchain_groq import ChatGroq

def budget_node(state):
    
    print("Budget Agent")
    itinerary = state.get("itinerary", "")
    budget = state.get("budget", 0)
    feedback = state.get("active_feedback", "")
    
    llm = ChatGroq(model="llama-3.1-8b-instant")
    
    prompt = f"""
    You are an expert travel budget optimizer. Review the following draft itinerary.
    The user's total budget is ₹{budget}.
    """
    
    if feedback:
        prompt += f'\nIMPORTANT FEEDBACK: The user explicitly requested: "{feedback}". Ensure your adjustments reflect this.\n'
        
    prompt += f"""
    Draft Itinerary:
    {itinerary}
    
    Assign a realistic estimated cost (in ₹) to each activity, meal, and daily transport.
    If the total cost significantly exceeds ₹{budget}, rewrite the itinerary to be cheaper (e.g., swap expensive dinners for street food, remove costly tours).
    If it is well under budget, you can upgrade certain experiences.
    
    Return the fully rewritten itinerary with inline price estimates and a final total cost.
    """
    
    response = llm.invoke([HumanMessage(content=prompt)])
    
    return {"itinerary": response.content}
