import os
import sys

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from tools.hotel_api import search_hotels

def stay_node(state):
   
    print("Stay Recommender Agent ")
    destination = state.get("destination", "")
    budget = state.get("budget", 0)
    days = state.get("days", 1)
    

    hotel_budget = budget * 0.4
    
    hotel_options = search_hotels(destination, budget, days)
    
    
    hotels_str = "### Recommended Accommodations\n"
    for hotel in hotel_options:
        hotels_str += f"- **{hotel['name']}** | Rating: {hotel['rating']} | Cost: ₹{hotel['cost_per_night']}/night | {hotel['location']}\n"
    
    return {"hotels": hotels_str}
