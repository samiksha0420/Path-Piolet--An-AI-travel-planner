from langchain_community.tools import DuckDuckGoSearchRun
import json

def get_attractions(destination: str, interests: list[str]) -> list[str]:
  
    search = DuckDuckGoSearchRun()
    interests_query = ", ".join(interests) if interests else "general attractions"
    query = f"Top {interests_query} in {destination} to visit"
    
    try:
        results = search.run(query)
       
        return [results]
    except Exception as e:
        return [f"Error finding attractions: {str(e)}"]
