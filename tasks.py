# isort: skip_file
# fmt: off
from crewai import Task
from agents import (
    create_travel_researcher,
    create_itinerary_planner,
    create_accommodation_specialist,
    create_budget_analyst,
    create_packing_specialist
)


def create_research_task(destination, num_days, travel_theme, activity_preferences, budget):
    researcher = create_travel_researcher()

    return Task(
        description=f"""
        Conduct comprehensive research about {destination} for a {num_days}-day {travel_theme.lower()} trip.

        USER PREFERENCES:
        - Desired activities: {activity_preferences}
        - Budget level: {budget}
        - Travel style: {travel_theme}
        - Trip duration: {num_days} days

        RESEARCH REQUIREMENTS (Provide detailed information on):
        1. **Top Attractions & Landmarks**: Must-see places with descriptions
        2. **Local Culture & Customs**: Etiquette, traditions, cultural norms
        3. **Weather & Best Time to Visit**: Climate patterns, seasonal considerations
        4. **Safety & Travel Advisories**: Current safety situation, areas to avoid
        5. **Local Transportation**: Best ways to get around, costs, tips
        6. **Local Cuisine**: Must-try foods, best restaurants, dining customs
        7. **Hidden Gems**: Off-the-beaten-path experiences
        8. **Language & Communication**: Basic phrases, English accessibility
        9. **Visa & Entry Requirements**: If mentioned by user
        10. **Unique Experiences**: Activities matching {activity_preferences}

        Provide a well-organized, detailed report with specific recommendations.
        Include practical tips and insider knowledge.
        """,
        agent=researcher,
        expected_output="A comprehensive destination research report with sections covering all key aspects of travel to this location."
    )


def create_accommodation_task(destination, travel_theme, budget, hotel_rating, num_days, activity_preferences):
    accommodation_specialist = create_accommodation_specialist()

    return Task(
        description=f"""
        Find and evaluate accommodation and dining options in {destination} for a {travel_theme.lower()} trip.

        CRITERIA:
        - Budget: {budget}
        - Preferred hotel rating: {hotel_rating}
        - Travel style: {travel_theme}
        - Trip duration: {num_days} days
        - Activity preferences: {activity_preferences}

        PROVIDE DETAILED RECOMMENDATIONS FOR:

        1. **HOTELS** (3-5 options):
           - Names, locations, and ratings
           - Price ranges and value assessment
           - Key amenities and unique features
           - Proximity to attractions and transportation
           - Why they're suitable for {travel_theme}

        2. **RESTAURANTS** (5-8 options, categorized):
           - Fine dining/special occasion restaurants
           - Local/authentic dining experiences
           - Casual/budget-friendly options
           - Breakfast/brunch spots
           - Bars or nightlife if relevant

        3. **DINING STRATEGY**:
           - Suggested meal plans for different days
           - Local food experiences to prioritize
           - Budget allocation tips
           - Reservation recommendations

        4. **ALTERNATIVE ACCOMMODATIONS** (if relevant):
           - Boutique hotels, B&Bs, vacation rentals
           - Unique stays (treehouses, heritage properties, etc.)

        Focus on establishments that enhance the {travel_theme} experience.
        """,
        agent=accommodation_specialist,
        expected_output="A curated accommodation and dining guide with detailed analysis and strategic recommendations."
    )


def create_activities_task(destination, travel_theme, activity_preferences, num_days):
    researcher = create_travel_researcher()

    return Task(
        description=f"""
        Research and recommend specific activities and experiences in {destination} for a {travel_theme.lower()} trip.

        ACTIVITY CRITERIA:
        - Destination: {destination}
        - Travel style: {travel_theme}
        - Preferred activities: {activity_preferences}
        - Trip duration: {num_days} days

        PROVIDE:

        1. **CATEGORIZED ACTIVITIES**:
           - Cultural & Historical (museums, monuments, heritage sites)
           - Outdoor & Adventure (hiking, water sports, nature experiences)
           - Relaxation & Wellness (spas, beaches, peaceful spots)
           - Food & Drink (cooking classes, food tours, tastings)
           - Shopping & Markets (local markets, shopping districts)
           - Nightlife & Entertainment (if relevant)

        2. **SPECIALIZED EXPERIENCES** matching {activity_preferences}:
           - Detailed descriptions of each recommended activity
           - Time requirements and best time of day
           - Cost estimates and booking information
           - Difficulty levels and suitability

        3. **ACTIVITY SCHEDULING TIPS**:
           - Logical grouping by location
           - Time estimates for each activity
           - Combinations that work well together
           - Rest periods and pacing advice

        4. **LOCAL EVENTS & SEASONAL ACTIVITIES**:
           - Festivals, exhibitions, or special events during travel dates
           - Seasonal activities unique to travel period

        Prioritize activities that align with {travel_theme} and {activity_preferences}.
        """,
        agent=researcher,
        expected_output="A comprehensive activity guide with categorized recommendations and detailed information."
    )


def create_itinerary_task(destination, num_days, travel_theme, activity_preferences, budget):
    planner = create_itinerary_planner()

    return Task(
        description=f"""
        Create a detailed, optimized {num_days}-day itinerary for {destination} that perfectly matches the user's preferences.

        ITINERARY PARAMETERS:
        - Destination: {destination}
        - Duration: {num_days} days
        - Travel style: {travel_theme}
        - Budget: {budget}
        - Preferred activities: {activity_preferences}

        ITINERARY STRUCTURE:

        For EACH DAY, include:
        **Morning** (8:00 AM - 12:00 PM):
        - Primary activity with detailed description
        - Transportation method and time
        - Breakfast recommendation
        - Estimated cost

        **Afternoon** (12:00 PM - 5:00 PM):
        - Main activities (lunch + 1-2 activities)
        - Travel time between locations
        - Lunch recommendation
        - Rest periods if needed

        **Evening** (5:00 PM - 10:00 PM):
        - Evening activities or relaxation
        - Dinner recommendation
        - Nightlife or entertainment options
        - Return to accommodation timing

        **Additional for Each Day**:
        - Daily budget breakdown
        - Distance and travel logistics
        - Photo opportunities and best spots
        - Alternative options (weather backup, plan B)
        - Important reminders (booking requirements, etc.)

        **Overall Itinerary Features**:
        - Logical geographic flow minimizing travel time
        - Balanced pacing (not too rushed, not too slow)
        - Mix of activities matching {travel_theme}
        - Incorporation of {activity_preferences}
        - Budget considerations throughout
        - Local experiences and authentic moments

        Create an engaging, memorable itinerary that tells a story throughout the trip.
        """,
        agent=planner,
        expected_output=f"A comprehensive {num_days}-day itinerary with hourly schedules, detailed activity descriptions, logistics, and practical tips.",
        context=[]  # Will be filled with previous tasks
    )


def create_budget_task(destination, num_days, budget, travel_theme, activity_preferences):
    budget_analyst = create_budget_analyst()

    return Task(
        description=f"""
        Create a detailed budget analysis for a {num_days}-day {travel_theme.lower()} trip to {destination}.

        BUDGET PARAMETERS:
        - Destination: {destination}
        - Duration: {num_days} days
        - Budget level: {budget}
        - Travel style: {travel_theme}
        - Activity preferences: {activity_preferences}

        PROVIDE COMPREHENSIVE BUDGET BREAKDOWN:

        1. **ACCOMMODATION** ({num_days} nights):
           - Budget range per night based on {budget} level
           - Total accommodation cost
           - Money-saving tips for lodging
           - Recommended booking strategies

        2. **FOOD & DINING** (per day and total):
           - Breakfast, lunch, dinner estimates
           - Snacks and drinks
           - Fine dining vs. local food costs
           - Tipping culture and amounts

        3. **ACTIVITIES & ENTERTAINMENT**:
           - Entrance fees for attractions
           - Tour and guide costs
           - Activity-specific costs ({activity_preferences})
           - Free or low-cost alternatives

        4. **TRANSPORTATION**:
           - Local transportation daily budget
           - Taxi/Uber estimates
           - Public transport passes
           - Inter-city travel if needed

        5. **MISCELLANEOUS**:
           - Souvenirs and shopping
           - Emergency fund recommendation
           - Travel insurance estimate
           - SIM card/local communication

        6. **TOTAL BUDGET SUMMARY**:
           - Low, medium, and high estimates
           - Daily average cost
           - Cost-saving strategies specific to {destination}
           - Areas where splurging is worth it

        7. **BUDGETING TIPS** for {travel_theme}:
           - How to allocate budget for priorities
           - When to book for best prices
           - Hidden costs to watch for
           - Currency exchange advice

        Provide both detailed breakdown and easy-to-understand summaries.
        """,
        agent=budget_analyst,
        expected_output="A comprehensive budget analysis with detailed cost breakdowns, savings tips, and financial planning advice."
    )


def create_packing_task(destination, num_days, travel_theme, activity_preferences):
    packing_specialist = create_packing_specialist()

    return Task(
        description=f"""
        Create a comprehensive packing list and preparation guide for a {num_days}-day {travel_theme.lower()} trip to {destination}.

        PACKING CONSIDERATIONS:
        - Destination: {destination} (consider climate, culture, activities)
        - Duration: {num_days} days
        - Travel style: {travel_theme}
        - Planned activities: {activity_preferences}

        PROVIDE DETAILED PACKING LISTS:

        1. **CLOTHING** (categorized by activity):
           - Daytime exploration outfits
           - Evening/dining attire
           - Activity-specific clothing ({activity_preferences})
           - Layering options for weather changes
           - Footwear for different purposes

        2. **ESSENTIALS & DOCUMENTS**:
           - Travel documents (passport, visas, copies)
           - Money and payment methods
           - Technology (adapters, chargers, devices)
           - Health and medications
           - Safety items

        3. **ACTIVITY-SPECIFIC GEAR**:
           - Equipment needed for {activity_preferences}
           - Special clothing or accessories
           - Rental vs. bring decisions

        4. **PERSONAL CARE**:
           - Toiletries and personal items
           - Skincare and sun protection
           - Medications and first aid

        5. **TRAVEL COMFORT**:
           - Flight/travel comfort items
           - Day bag essentials
           - Entertainment for downtime

        6. **PRE-TRIP PREPARATION**:
           - Things to do before departure
           - Home preparation checklist
           - Last-minute reminders

        7. **DESTINATION-SPECIFIC TIPS**:
           - Cultural considerations for clothing
           - Weather-appropriate items
           - Local shopping opportunities
           - What NOT to bring

        Organize by category and provide reasoning for each item.
        Include quantities and packing tips.
        """,
        agent=packing_specialist,
        expected_output="A comprehensive packing list and preparation guide tailored to the specific destination, duration, and travel style."
    )
