# isort: skip_file
# fmt: off
import streamlit as st
import os
from datetime import datetime
import json
from dotenv import load_dotenv
import sys
import traceback

# Set up Streamlit UI FIRST - This MUST be the first Streamlit command
st.set_page_config(page_title="🌍 AI Travel Planner", layout="wide")

# Load environment variables AFTER set_page_config
load_dotenv()

# Custom CSS - Before any other Streamlit output
st.markdown("""
    <style>
    .main-header {
        text-align: center;
        font-size: 42px;
        font-weight: bold;
        color: #FF6B35;
        margin-bottom: 10px;
        background: linear-gradient(45deg, #FF6B35, #FFA62E);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    .sub-header {
        text-align: center;
        font-size: 20px;
        color: #666;
        margin-bottom: 40px;
    }
    .section-header {
        font-size: 24px;
        color: #2E86AB;
        margin-top: 30px;
        margin-bottom: 20px;
        padding-bottom: 10px;
        border-bottom: 2px solid #2E86AB;
    }
    .info-box {
        background-color: #F0F7FF;
        padding: 20px;
        border-radius: 10px;
        border-left: 5px solid #2E86AB;
        margin-bottom: 20px;
    }
    .flight-card {
        background: white;
        padding: 20px;
        border-radius: 10px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        margin-bottom: 20px;
        border: 1px solid #E0E0E0;
    }
    .stButton > button {
        background: linear-gradient(45deg, #FF6B35, #FFA62E);
        color: white;
        font-weight: bold;
        border: none;
        padding: 12px 24px;
        border-radius: 8px;
        font-size: 16px;
        width: 100%;
    }
    .stButton > button:hover {
        background: linear-gradient(45deg, #FFA62E, #FF6B35);
        box-shadow: 0 4px 8px rgba(255,107,53,0.3);
    }
    .result-box {
        background: white;
        padding: 25px;
        border-radius: 15px;
        box-shadow: 0 6px 12px rgba(0,0,0,0.1);
        margin: 20px 0;
        border: 1px solid #E0E0E0;
    }
    .api-warning {
        background-color: #FFF3CD;
        border: 1px solid #FFEEBA;
        color: #856404;
        padding: 15px;
        border-radius: 5px;
        margin: 10px 0;
    }
    .sidebar-status {
        font-size: 14px;
        margin-bottom: 10px;
    }
    .debug-box {
        background-color: #f8f9fa;
        border: 1px solid #dee2e6;
        border-radius: 5px;
        padding: 15px;
        margin: 10px 0;
        font-family: monospace;
        font-size: 12px;
    }
    </style>
""", unsafe_allow_html=True)

# Header
st.markdown('<h1 class="main-header">✈️ AI Travel Planning Assistant</h1>', unsafe_allow_html=True)
st.markdown('<p class="sub-header">Plan your perfect trip with AI-powered recommendations for flights, hotels, activities, and more!</p>', unsafe_allow_html=True)

# Get API keys
openai_key = os.getenv("OPENAI_API_KEY")
serper_key = os.getenv("SERPER_API_KEY")

# Set environment variables for CrewAI
if openai_key:
    os.environ["OPENAI_API_KEY"] = openai_key
if serper_key:
    os.environ["SERPER_API_KEY"] = serper_key

# Import CrewAI after setting environment variables
try:
    from crew import TravelPlanningCrew
    crewai_ready = True
    crewai_error = None
except Exception as e:
    crewai_ready = False
    crewai_error = str(e)
    st.sidebar.error(f"❌ CrewAI Import Error: {crewai_error}")

# Sidebar for Additional Preferences
with st.sidebar:
    st.markdown("## ⚙️ Environment & Preferences")

    # Environment Check
    st.markdown("### 🔍 Environment Check")

    if openai_key and openai_key != "your_openai_key_here" and len(openai_key) > 20:
        st.success("✅ OpenAI API Key: Loaded")
    else:
        st.error("❌ OpenAI API Key: Missing")
        st.info("Add to .env: OPENAI_API_KEY=sk-...")

    if serper_key and serper_key != "your_serper_key_here" and len(serper_key) > 10:
        st.success("✅ Serper API Key: Loaded")
    else:
        st.error("❌ Serper API Key: Missing")
        st.info("Add to .env: SERPER_API_KEY=...")

    # Check Python version
    python_version = sys.version.split()[0]
    st.info(f"🐍 Python: {python_version}")

    if crewai_ready:
        st.success("✅ CrewAI: Ready")
    elif crewai_error:
        st.error(f"❌ CrewAI Error: {crewai_error[:100]}...")

    st.markdown("---")

    # Travel Preferences
    st.markdown("### 🏨 Accommodation")
    hotel_rating = st.selectbox(
        "**Hotel Rating Preference**",
        ["⭐ Any", "⭐⭐ 2-Star", "⭐⭐⭐ 3-Star", "⭐⭐⭐⭐ 4-Star", "⭐⭐⭐⭐⭐ 5-Star"]
    )

    st.markdown("### 🧳 Travel Preferences")
    flight_class = st.radio(
        "**Flight Class Preference**",
        ["Economy", "Premium Economy", "Business", "First Class"]
    )

    st.markdown("### 📋 Pre-Travel Checklist")
    visa_check = st.checkbox("Check Visa Requirements", value=True)
    insurance = st.checkbox("Travel Insurance Recommended", value=True)
    vaccinations = st.checkbox("Check Vaccination Requirements", value=True)

    st.markdown("### 💡 Tips")
    st.info("""
    **For best results:**
    - Be specific about destination
    - Mention preferred activities
    - Consider season and weather
    - Review all recommendations
    """)

# Show API warning if keys are missing
if not openai_key or not serper_key:
    st.markdown("""
    <div class="api-warning">
    ⚠️ <strong>API Keys Required</strong><br>
    Please add your API keys to the <code>.env</code> file in your project folder:<br><br>
    
    <code>OPENAI_API_KEY=your_openai_key_here</code><br>
    <code>SERPER_API_KEY=your_serper_key_here</code><br><br>
    
    Get your keys from:<br>
    • OpenAI: https://platform.openai.com/api-keys<br>
    • Serper: https://serper.dev/api-key
    </div>
    """, unsafe_allow_html=True)

# Main Input Section
col1, col2 = st.columns(2)

with col1:
    st.markdown("### 🛫 Departure")
    source = st.text_input("**Departure City (IATA Code)**", "BOM",
                          help="Enter 3-letter airport code, e.g., BOM for Mumbai, DEL for Delhi")

with col2:
    st.markdown("### 🛬 Destination")
    destination = st.text_input("**Destination City or Country**", "Bali, Indonesia",
                               help="Enter city name, country, or specific destination")

st.markdown("---")

# Trip Details
st.markdown("### 📅 Trip Details")
col3, col4, col5 = st.columns(3)

with col3:
    num_days = st.slider("**Trip Duration (days)**", 1, 30, 7,
                        help="Select the number of days for your trip")

with col4:
    travel_theme = st.selectbox(
        "**Travel Style**",
        ["🏖️ Beach & Relaxation", "🏔️ Adventure & Outdoor", "🎨 Culture & History",
         "🍜 Food & Culinary", "👨‍👩‍👧‍👦 Family Vacation", "💑 Romantic Getaway",
         "🧘‍♀️ Wellness & Spa", "🎭 City Break"]
    )

with col5:
    budget = st.selectbox(
        "**Budget Level**",
        ["💰 Budget", "💵 Moderate", "💎 Luxury"]
    )

# Activity Preferences
st.markdown("### 🌟 What do you enjoy doing?")
activity_preferences = st.text_area(
    "**Describe your ideal activities** (e.g., hiking, museum visits, beach relaxation, local food experiences)",
    "Exploring local culture, trying authentic food, visiting historical sites, and relaxing at beaches",
    height=100
)

# Dates
col6, col7 = st.columns(2)
with col6:
    departure_date = st.date_input("**Departure Date**",
                                   value=datetime.now().date())
with col7:
    return_date = st.date_input("**Return Date**",
                                value=datetime.now().date())

st.markdown("---")

# Generate Button
generate_col1, generate_col2, generate_col3 = st.columns([1, 2, 1])
with generate_col2:
    generate_button = st.button("🚀 **GENERATE TRAVEL PLAN**",
                                use_container_width=True,
                                help="Click to generate your personalized travel plan",
                                disabled=not (openai_key and serper_key and crewai_ready))

# Flight Information Section (Simplified)
def display_flight_info(source, destination, departure_date, return_date):
    st.markdown('<div class="section-header">✈️ Flight Information</div>', unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown('<div class="flight-card">', unsafe_allow_html=True)
        st.markdown("**✈️ Suggested Airlines**")
        st.markdown("• Emirates")
        st.markdown("• Singapore Airlines")
        st.markdown("• Qatar Airways")
        st.markdown("</div>", unsafe_allow_html=True)

    with col2:
        st.markdown('<div class="flight-card">', unsafe_allow_html=True)
        st.markdown("**💰 Estimated Cost**")
        st.markdown(f"**Economy:** $800-$1200")
        st.markdown(f"**Business:** $2500-$4000")
        st.markdown(f"**First:** $5000+")
        st.markdown("</div>", unsafe_allow_html=True)

    with col3:
        st.markdown('<div class="flight-card">', unsafe_allow_html=True)
        st.markdown("**🔍 Search Directly**")
        st.markdown(f"[Google Flights](https://www.google.com/travel/flights?q={source}+to+{destination}+{departure_date})")
        st.markdown("[Skyscanner](https://www.skyscanner.com)")
        st.markdown("[Kayak](https://www.kayak.com)")
        st.markdown("</div>", unsafe_allow_html=True)

# Main Execution
if generate_button:
    # Validate inputs
    if not destination:
        st.error("⚠️ Please enter a destination.")
        st.stop()

    if departure_date >= return_date:
        st.error("⚠️ Return date must be after departure date.")
        st.stop()

    # Check API keys again
    if not openai_key or not serper_key:
        st.error("⚠️ API keys not configured. Please check your .env file.")
        st.stop()

    if not crewai_ready:
        st.error("⚠️ CrewAI failed to initialize. Check the error in sidebar.")
        st.stop()

    # Display flight info
    display_flight_info(source, destination, departure_date, return_date)

    # Show processing message
    progress_placeholder = st.empty()

    with progress_placeholder.container():
        st.markdown("---")
        st.markdown("### 🤖 AI Crew is Planning Your Trip...")

        progress_col1, progress_col2, progress_col3 = st.columns(3)
        with progress_col1:
            st.info("🔍 **Researching Destination**")
        with progress_col2:
            st.info("🏨 **Finding Accommodations**")
        with progress_col3:
            st.info("🗺️ **Creating Itinerary**")

        progress_bar = st.progress(0)
        status_text = st.empty()

    # Run CrewAI
    try:
        # Update status
        status_text.text("Initializing AI agents...")
        progress_bar.progress(10)

        # Create and run travel crew
        travel_crew = TravelPlanningCrew(
            destination=destination,
            num_days=num_days,
            travel_theme=travel_theme,
            activity_preferences=activity_preferences,
            budget=budget,
            hotel_rating=hotel_rating
        )

        # Simulate progress updates
        status_text.text("Researching destination...")
        progress_bar.progress(20)

        status_text.text("Finding accommodations...")
        progress_bar.progress(40)

        status_text.text("Planning activities...")
        progress_bar.progress(60)

        status_text.text("Creating itinerary...")
        progress_bar.progress(80)

        # Get results
        crew_result = travel_crew.run()

        status_text.text("Finalizing plan...")
        progress_bar.progress(100)

        # Clear progress
        progress_placeholder.empty()

        # Display Results
        st.markdown("---")

        # DEBUG: Show what we got
        with st.expander("🔧 Debug: Crew Result Structure", expanded=False):
            st.write(f"Type of crew_result: {type(crew_result)}")

            if hasattr(crew_result, '__dict__'):
                st.write("Crew Result Attributes:", crew_result.__dict__.keys())

            if hasattr(crew_result, 'raw'):
                st.write("Has 'raw' attribute")

            if hasattr(crew_result, 'tasks'):
                st.write(f"Number of tasks: {len(crew_result.tasks)}")
                for i, task in enumerate(crew_result.tasks):
                    st.write(f"\nTask {i}:")
                    if hasattr(task, '__dict__'):
                        st.write(f"  Task attributes: {list(task.__dict__.keys())}")
                    if hasattr(task, 'result'):
                        st.write(f"  Has result attribute")
                        # Show preview of result
                        result_preview = str(task.result)[:200] + "..." if len(str(task.result)) > 200 else str(task.result)
                        st.write(f"  Result preview: {result_preview}")

        # Display success message
        st.success("✅ **Travel Plan Generated Successfully!**")

        # Display ALL results in organized sections
        st.markdown("---")
        st.markdown("## 📋 Complete Travel Plan")

        # Check if crew_result has tasks
        if hasattr(crew_result, 'tasks') and crew_result.tasks:
            # Task 1: Destination Research
            if len(crew_result.tasks) > 0 and hasattr(crew_result.tasks[0], 'result'):
                with st.expander("🔍 **Destination Research**", expanded=True):
                    st.markdown("### 📖 Comprehensive Destination Guide")
                    research_result = crew_result.tasks[0].result
                    if hasattr(research_result, 'raw'):
                        st.markdown(research_result.raw)
                    elif hasattr(research_result, '__str__'):
                        st.markdown(str(research_result))
                    else:
                        st.write(research_result)

            # Task 2: Accommodation & Dining
            if len(crew_result.tasks) > 1 and hasattr(crew_result.tasks[1], 'result'):
                with st.expander("🏨 **Hotels & Restaurants**", expanded=True):
                    st.markdown("### 🛌 Accommodation & Dining Guide")
                    acc_result = crew_result.tasks[1].result
                    if hasattr(acc_result, 'raw'):
                        st.markdown(acc_result.raw)
                    elif hasattr(acc_result, '__str__'):
                        st.markdown(str(acc_result))
                    else:
                        st.write(acc_result)

            # Task 3: Activities & Experiences
            if len(crew_result.tasks) > 2 and hasattr(crew_result.tasks[2], 'result'):
                with st.expander("🎯 **Activities & Experiences**", expanded=True):
                    st.markdown("### 🎪 Things to Do")
                    act_result = crew_result.tasks[2].result
                    if hasattr(act_result, 'raw'):
                        st.markdown(act_result.raw)
                    elif hasattr(act_result, '__str__'):
                        st.markdown(str(act_result))
                    else:
                        st.write(act_result)

            # Task 4: Budget Analysis
            if len(crew_result.tasks) > 3 and hasattr(crew_result.tasks[3], 'result'):
                with st.expander("💰 **Budget Analysis**", expanded=True):
                    st.markdown("### 💵 Cost Breakdown")
                    budget_result = crew_result.tasks[3].result
                    if hasattr(budget_result, 'raw'):
                        st.markdown(budget_result.raw)
                    elif hasattr(budget_result, '__str__'):
                        st.markdown(str(budget_result))
                    else:
                        st.write(budget_result)

            # Task 5: Packing List
            if len(crew_result.tasks) > 4 and hasattr(crew_result.tasks[4], 'result'):
                with st.expander("🧳 **Packing List**", expanded=True):
                    st.markdown("### 🎒 What to Pack")
                    packing_result = crew_result.tasks[4].result
                    if hasattr(packing_result, 'raw'):
                        st.markdown(packing_result.raw)
                    elif hasattr(packing_result, '__str__'):
                        st.markdown(str(packing_result))
                    else:
                        st.write(packing_result)

            # Task 6: Itinerary
            if len(crew_result.tasks) > 5 and hasattr(crew_result.tasks[5], 'result'):
                with st.expander("🗺️ **Daily Itinerary**", expanded=True):
                    st.markdown(f"### 📅 {num_days}-Day Itinerary for {destination}")
                    itinerary_result = crew_result.tasks[5].result
                    if hasattr(itinerary_result, 'raw'):
                        st.markdown(itinerary_result.raw)
                    elif hasattr(itinerary_result, '__str__'):
                        st.markdown(str(itinerary_result))
                    else:
                        st.write(itinerary_result)
        else:
            # Fallback: Display raw output
            st.warning("No task structure found. Displaying raw output...")

            # Try to extract and display structured content
            if hasattr(crew_result, 'raw'):
                output_text = str(crew_result.raw)
            else:
                output_text = str(crew_result)

            # Try to parse the output into sections
            lines = output_text.split('\n')

            # Create tabs for different sections
            tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
                "📖 Full Plan", "🏨 Accommodation", "🎯 Activities", 
                "💰 Budget", "🧳 Packing", "🗺️ Itinerary"
            ])

            with tab1:
                st.markdown("### Complete Travel Plan")
                st.markdown(output_text)

            with tab2:
                # Extract accommodation-related content
                acc_lines = []
                for line in lines:
                    if any(keyword in line.lower() for keyword in ['hotel', 'accommodation', 'resort', 'inn', 'stay', 'lodging']):
                        acc_lines.append(line)
                if acc_lines:
                    st.markdown("### Accommodation Recommendations")
                    st.markdown("\n".join(acc_lines[:50]))
                else:
                    st.info("No accommodation details found")

            with tab3:
                # Extract activity-related content
                act_lines = []
                for line in lines:
                    if any(keyword in line.lower() for keyword in ['activity', 'things to do', 'visit', 'explore', 'tour', 'sightseeing']):
                        act_lines.append(line)
                if act_lines:
                    st.markdown("### Activities & Experiences")
                    st.markdown("\n".join(act_lines[:50]))
                else:
                    st.info("No activity details found")

            with tab4:
                # Extract budget-related content
                budget_lines = []
                for line in lines:
                    if any(keyword in line.lower() for keyword in ['budget', 'cost', 'price', '$', 'usd', 'rupee', 'expense']):
                        budget_lines.append(line)
                if budget_lines:
                    st.markdown("### Budget Analysis")
                    st.markdown("\n".join(budget_lines[:50]))
                else:
                    st.info("No budget details found")

            with tab5:
                # Extract packing-related content
                packing_lines = []
                for line in lines:
                    if any(keyword in line.lower() for keyword in ['pack', 'luggage', 'clothes', 'essentials', 'bring', 'wear']):
                        packing_lines.append(line)
                if packing_lines:
                    st.markdown("### Packing List")
                    st.markdown("\n".join(packing_lines[:50]))
                else:
                    st.info("No packing details found")

            with tab6:
                # Extract itinerary-related content
                itinerary_lines = []
                for i, line in enumerate(lines):
                    if 'day' in line.lower() or 'itinerary' in line.lower():
                        # Get this line and next 20 lines as context
                        context = '\n'.join(lines[i:i+20])
                        itinerary_lines.append(context)

                if itinerary_lines:
                    st.markdown("### Daily Itinerary")
                    for section in itinerary_lines[:5]:
                        st.markdown(section)
                        st.markdown("---")
                else:
                    st.info("No itinerary details found")

        # Export Options
        st.markdown("---")
        st.markdown("### 💾 Export Your Plan")
        col1, col2, col3 = st.columns(3)

        with col1:
            if st.button("📄 Save as Text"):
                st.success("Text file saved (simulated)")

        with col2:
            if st.button("📧 Email Itinerary"):
                st.success("Email sent (simulated)")

        with col3:
            if st.button("🖨️ Print Plan"):
                st.success("Ready for printing (simulated)")

    except Exception as e:
        st.error(f"❌ Error generating travel plan: {str(e)}")

        # Show full traceback for debugging
        with st.expander("🔧 View Error Details", expanded=False):
            st.code(traceback.format_exc())

        # Show specific troubleshooting based on error
        if "api_key" in str(e).lower():
            st.info("""
            **API Key Issue Detected:**
            1. Check your .env file exists
            2. Ensure OPENAI_API_KEY is set correctly
            3. Make sure your OpenAI account has credits
            4. Verify the key starts with 'sk-'
            """)
        elif "rate limit" in str(e).lower() or "quota" in str(e).lower():
            st.info("""
            **Rate Limit/Quota Issue:**
            1. You may have exceeded your OpenAI quota
            2. Check your usage at platform.openai.com
            3. Wait a few minutes and try again
            4. Try a smaller/shorter trip plan
            """)
        elif "connection" in str(e).lower() or "timeout" in str(e).lower():
            st.info("""
            **Connection Issue:**
            1. Check your internet connection
            2. Try again in a few minutes
            3. The API service might be temporarily unavailable
            """)
        else:
            st.info("""
            **General Troubleshooting:**
            1. Check your API keys in .env file
            2. Ensure you have sufficient API credits
            3. Try a different destination
            4. Reduce trip duration if needed
            5. Check the error details above for more information
            """)

# Footer
st.markdown("---")
st.markdown(
    """
    <div style='text-align: center; color: #666; padding: 20px;'>
        <p>Powered by <strong>CrewAI</strong> 🤖 | OpenAI GPT-4 | Serper API</p>
        <p>Note: Flight prices are estimates. Please check booking sites for actual prices.</p>
        <p style='font-size: 12px; color: #999;'>
        Need help? Check that your .env file has valid API keys and your OpenAI account has credits.
        </p>
    </div>
    """,
    unsafe_allow_html=True
)