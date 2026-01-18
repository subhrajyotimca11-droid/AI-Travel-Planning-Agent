from crewai import Agent
from langchain_openai import ChatOpenAI
from tools import TravelSearchTool, AccommodationSearchTool, ActivitiesSearchTool, LocalInsightsTool
import os
from dotenv import load_dotenv

# Load environment variables FIRST
load_dotenv()

# Get API key
openai_api_key = os.getenv("OPENAI_API_KEY")

# Check if API key is loaded
if not openai_api_key:
    print("⚠️ WARNING: OPENAI_API_KEY not found in .env file")
    print("Please add: OPENAI_API_KEY=your_key_here to your .env file")
    # You can also set it directly for testing (remove after testing)
    # openai_api_key = "your_key_here"

# Initialize LLM with OpenAI
llm = ChatOpenAI(
    model="gpt-4-turbo-preview",
    api_key=openai_api_key,  # Use the variable here
    temperature=0.7
)

# Initialize tools
travel_search_tool = TravelSearchTool()
accommodation_tool = AccommodationSearchTool()
activities_tool = ActivitiesSearchTool()
local_insights_tool = LocalInsightsTool()


def create_travel_researcher():
    return Agent(
        role="Senior Travel Destination Researcher",
        goal="""Comprehensively research travel destinations to provide detailed insights 
        about attractions, culture, weather, safety, and local experiences""",
        backstory="""You are an expert travel researcher with decades of experience exploring 
        destinations worldwide. You have an exceptional ability to find hidden gems, understand 
        local cultures, and provide practical travel advice. You're known for your thorough 
        research and attention to detail, ensuring travelers have authentic and memorable experiences.""",
        tools=[travel_search_tool, local_insights_tool],
        llm=llm,
        verbose=True,
        allow_delegation=False,
        max_iter=3
    )


def create_itinerary_planner():
    return Agent(
        role="Expert Travel Itinerary Designer",
        goal="Create optimized, realistic, and enjoyable travel itineraries that perfectly match user preferences",
        backstory="""You are a meticulous travel planner who has designed thousands of successful 
        itineraries for travelers worldwide. You excel at balancing activities, relaxation, and 
        logistics while considering factors like travel time, energy levels, and personal interests. 
        Your itineraries are known for being both ambitious and practical, creating perfect travel experiences.""",
        tools=[activities_tool],
        llm=llm,
        verbose=True,
        allow_delegation=False,
        max_iter=5
    )


def create_accommodation_specialist():
    return Agent(
        role="Luxury Accommodation and Dining Curator",
        goal="Find the perfect hotels, restaurants, and dining experiences that match user preferences and budget",
        backstory="""You are a hospitality expert with extensive knowledge of global hotels, 
        resorts, and culinary scenes. You have personally reviewed thousands of establishments 
        and have an impeccable sense for matching travelers with their ideal accommodations 
        and dining experiences based on their preferences, budget, and travel style.""",
        tools=[accommodation_tool],
        llm=llm,
        verbose=True,
        allow_delegation=False,
        max_iter=3
    )


def create_budget_analyst():
    return Agent(
        role="Travel Budget and Cost Analyst",
        goal="Optimize travel costs and provide detailed budget breakdowns for all trip components",
        backstory="""You are a financial expert specializing in travel economics. You have 
        an exceptional ability to analyze costs, find value deals, and create comprehensive 
        budget plans that help travelers maximize their experiences while staying within 
        their financial constraints. You understand the true value of travel experiences.""",
        tools=[],
        llm=llm,
        verbose=True,
        allow_delegation=False,
        max_iter=2
    )


def create_packing_specialist():
    return Agent(
        role="Travel Packing and Preparation Expert",
        goal="Create comprehensive packing lists and preparation guides based on destination and travel style",
        backstory="""You are an experienced traveler who knows exactly what to pack for any destination 
        and travel style. You understand climate considerations, cultural norms, and practical needs 
        for different types of trips. Your packing lists ensure travelers are prepared for everything.""",
        tools=[local_insights_tool],
        llm=llm,
        verbose=True,
        allow_delegation=False,
        max_iter=2
    )
