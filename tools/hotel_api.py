import random
import requests

def search_hotels(destination: str, budget: float, days: int) -> list[dict]:
   
    options = []
    daily_budget = budget / days if days > 0 else budget
    target_price = daily_budget * 0.4
    
    try:
        url = f"https://nominatim.openstreetmap.org/search?q=hotel+in+{destination}&format=json&limit=5"
        headers = {'User-Agent': 'TravelPlannerApp/1.0'}
        res = requests.get(url, headers=headers).json()
        
        for item in res:
            name = item.get("name", f"Hotel in {destination}")
       
            if not name:
                name = item.get("display_name", "").split(",")[0]
            
            price = max(1000, random.uniform(target_price * 0.5, target_price * 1.5))
            
            options.append({
                "name": name,
                "cost_per_night": round(price, 2),
                "rating": round(random.uniform(3.5, 5.0), 1),
                "location": item.get("display_name", f"Near {destination}")
            })
            
    except Exception as e:
        print(f"Error fetching hotels: {e}")
        

    if not options:
        prefixes = ["Grand", "Boutique", "Budget", "Luxury", "Central"]
        for i in range(3):
            price = max(1000, random.uniform(target_price * 0.5, target_price * 1.5))
            options.append({
                "name": f"{random.choice(prefixes)} {destination} Hotel",
                "cost_per_night": round(price, 2),
                "rating": round(random.uniform(3.0, 5.0), 1),
                "location": f"Near center of {destination}"
            })
            
    options.sort(key=lambda x: x["cost_per_night"])
    return options
