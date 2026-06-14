import requests

def get_coordinates(destination: str) -> tuple[float, float]:
   
    try:
        url = f"https://geocoding-api.open-meteo.com/v1/search?name={destination}&count=1"
        res = requests.get(url).json()
        if "results" in res and len(res["results"]) > 0:
            location = res["results"][0]
            return location["latitude"], location["longitude"]
    except Exception as e:
        pass
    
    # Fallback default (e.g. coordinates for an average place or 0,0)
    return 0.0, 0.0

def get_weather_forecast(lat: float, lon: float, start_date: str = None, end_date: str = None) -> dict:
   
    try:
        url = "https://api.open-meteo.com/v1/forecast"
        params = {
            "latitude": lat,
            "longitude": lon,
            "daily": ["temperature_2m_max", "temperature_2m_min", "precipitation_probability_max", "weathercode"],
            "timezone": "auto"
        }
        
        
        if start_date and end_date:
            params["start_date"] = start_date
            params["end_date"] = end_date
            
        response = requests.get(url, params=params)
        
        
        if response.status_code == 400 and "start_date" in params:
            
            del params["start_date"]
            del params["end_date"]
            response = requests.get(url, params=params)
            
        response.raise_for_status()
        return response.json()
    except Exception as e:
        return {"error": str(e)}

def analyze_weather_impact(forecast: dict) -> list[str]:
    
    warnings = []
    if "error" in forecast:
        return [f"Could not fetch weather: {forecast['error']}"]
    
    try:
        daily = forecast.get("daily", {})
        precip_probs = daily.get("precipitation_probability_max", [])
        max_temps = daily.get("temperature_2m_max", [])
        
        for i, prob in enumerate(precip_probs):
            if prob > 50:
                warnings.append(f"Day {i+1}: High chance of precipitation ({prob}%). Consider indoor activities.")
        for i, temp in enumerate(max_temps):
            if temp > 35:
                warnings.append(f"Day {i+1}: Extreme heat ({temp}°C). Avoid outdoor activities midday.")
            elif temp < 0:
                warnings.append(f"Day {i+1}: Freezing temperatures ({temp}°C). Dress warmly.")
    except Exception as e:
        warnings.append(f"Error analyzing weather: {str(e)}")
        
    return warnings
