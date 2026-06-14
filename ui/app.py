import streamlit as st
import os
import sys
import datetime
from dotenv import load_dotenv

# Load env variables (API keys)
load_dotenv()

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from graph.planner_graph import create_planner_graph

st.set_page_config(page_title="Dynamic Agentic AI Travel Planner", layout="wide")

st.title("PathPilot AI")
st.markdown("From destination to decision — powered by intelligent agents")

# Check for API key
if not os.getenv("GROQ_API_KEY"):
    st.warning("⚠️ GROQ_API_KEY is not set in the environment or .env file.")

# Sidebar for inputs
with st.sidebar:
    st.header("Trip Details")
    destination = st.text_input("Destination", value="Paris")
    
    # Date selection
    today = datetime.date.today()
    tomorrow = today + datetime.timedelta(days=1)
    default_end = today + datetime.timedelta(days=3)
    
    dates = st.date_input(
        "Travel Dates",
        value=(tomorrow, default_end),
        min_value=today
    )
    
    # Handle date range correctly
    if isinstance(dates, tuple) and len(dates) == 2:
        start_date, end_date = dates
        days = (end_date - start_date).days + 1
    else:
        start_date = tomorrow
        end_date = default_end
        days = 3
        st.warning("Please select a valid date range.")
        
    budget = st.number_input("Total Budget (₹)", min_value=1000, step=1000, value=50000)
    
    preferences_input = st.text_input("Interests (comma separated)", value="Museums, Food, History")
    preferences = [p.strip() for p in preferences_input.split(",")] if preferences_input else []
    
    plan_button = st.button("Generate Itinerary", type="primary")

# Session state initialization
if "trip_state" not in st.session_state:
    st.session_state.trip_state = None

# Main content area
app = create_planner_graph()

if plan_button:
    if not os.getenv("GROQ_API_KEY"):
        st.error("Please set the GROQ_API_KEY first.")
    else:
        st.info(f"Generating a {days}-day itinerary for {destination}...")
        
        # Initial state
        initial_state = {
            "destination": destination,
            "days": days,
            "start_date": start_date.strftime("%Y-%m-%d"),
            "end_date": end_date.strftime("%Y-%m-%d"),
            "budget": budget,
            "preferences": preferences,
            "attractions": "",
            "itinerary": "",
            "hotels": "",
            "weather_warnings": "",
            "transport_info": "",
            "user_feedback": "",
            "active_feedback": "",
            "next_node": ""
        }
        
        # Run graph
        with st.spinner("Agents are drafting your initial plan..."):
            try:
                st.session_state.trip_state = app.invoke(initial_state)
                st.success("Plan Generated!")
            except Exception as e:
                st.error(f"An error occurred during planning: {str(e)}")

# Display the state if it exists
if st.session_state.trip_state:
    state = st.session_state.trip_state
    
    tab1, tab2, tab3, tab4 = st.tabs(["Itinerary", "Accommodations", "Weather & Transport", "Raw Attractions Data"])
    
    with tab1:
        st.markdown("### Optimized Daily Itinerary")
        st.markdown(state.get("itinerary", "No itinerary generated."))
    
    with tab2:
        st.markdown(state.get("hotels", "No hotels generated."))
    
    with tab3:
        st.markdown("### Weather Impacts")
        st.markdown(state.get("weather_warnings", "No warnings."))
        st.markdown("---")
        st.markdown(state.get("transport_info", "No transport info."))
    
    with tab4:
        st.markdown("### Researched Attractions")
        st.markdown(state.get("attractions", "No attractions data."))

    # Interactive Replanning UI
    st.markdown("---")
    feedback = st.chat_input("Want to change something? (e.g., 'Make it cheaper', 'Swap day 2 museum for a park')")
    
    if feedback:
        st.session_state.trip_state["user_feedback"] = feedback
        with st.spinner("Replanner Agent is analyzing your request and updating the itinerary..."):
            try:
                st.session_state.trip_state = app.invoke(st.session_state.trip_state)
                st.rerun()
            except Exception as e:
                st.error(f"An error occurred during replanning: {str(e)}")
