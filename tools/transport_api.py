import random

def estimate_travel_time(origin: str, destination: str) -> dict:

    modes = ["walking", "transit", "driving"]
    mode = random.choice(modes)
    
   
    duration_mins = random.randint(10, 60)
    
    return {
        "origin": origin,
        "destination": destination,
        "suggested_mode": mode,
        "estimated_duration_minutes": duration_mins
    }
