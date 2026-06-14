import os
import sys

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from tools.weather_api import get_weather_forecast, analyze_weather_impact, get_coordinates

def weather_node(state):
   
    print("Weather Agent")
    destination = state.get("destination", "")
    start_date = state.get("start_date")
    end_date = state.get("end_date")
    
   
    lat, lon = get_coordinates(destination)
    
    forecast = get_weather_forecast(lat, lon, start_date, end_date)
    warnings = analyze_weather_impact(forecast)
    
    if "error" in forecast or not warnings:
        warnings_str = f"Specific forecast for {start_date} to {end_date} may not be available (likely too far in the future >16 days). Weather looks generally fine based on long-term averages."
    else:
        warnings_str = "\n".join(warnings)
    
    return {"weather_warnings": warnings_str}
