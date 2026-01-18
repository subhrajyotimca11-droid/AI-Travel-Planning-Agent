AI Travel Planning Agent - Documentation
📋 Project Overview
AI Travel Planning Agent is an intelligent travel planning system powered by CrewAI that creates personalized travel itineraries using AI agents. 
The system researches destinations, finds accommodations, plans activities, creates budgets, generates packing lists, and designs detailed daily itineraries.

Features
🤖 Multi-Agent AI System: 6 specialized AI agents working together

🔍 Real-time Research: Uses Serper API for up-to-date destination information

🏨 Smart Recommendations: Hotel, restaurant, and activity suggestions

💰 Budget Planning: Detailed cost breakdowns and expense tracking

🗺️ Personalized Itineraries: Day-by-day schedule with time allocations

🧳 Packing Lists: Destination-specific packing recommendations

✈️ Flight Information: Estimated costs and booking links

🎨 Beautiful UI: Streamlit-based interactive interface

Project Structure:
ai-travel-planner/
├── app.py                    # Main Streamlit application
├── crew.py                   # CrewAI orchestration
├── agents.py                 # AI agent definitions
├── tasks.py                  # Task definitions for agents
├── tools.py                  # Custom tools for web search
├── requirements.txt          # Python dependencies
├── .env                      # Environment variables (API keys)
├── .gitignore               # Git ignore file
├── README.md                # This documentation
└── test_crew.py             # Testing script

Setup Instructions:
1. Prerequisites
Python 3.10 or 3.11

Conda or virtual environment
API keys for:
OpenAI (GPT-4)
Serper API

2. Installation
   # Clone the repository
git clone https://github.com/yourusername/ai-travel-planner.git
cd ai-travel-planner

# Create Conda environment
conda create -p ./venv python=3.11 -y
conda activate ./venv

# Install dependencies
pip install -r requirements.txt

3. Configure API Keys
   Create a .env file in the project root:
   
   OPENAI_API_KEY=sk-your-openai-api-key-here
  SERPER_API_KEY=your-serper-api-key-here

5. Get API Keys
  OpenAI API Key:
  Serper API Key:

6.Running the Application
# Activate environment
conda activate ./venv

# Run the Streamlit app
streamlit run app.py

Key Components
Streamlit Frontend (app.py):

Interactive user interface

Real-time progress tracking

Results display with expandable sections

CrewAI Orchestration (crew.py):

Coordinates 6 AI agents

Manages task dependencies

Handles agent communication

AI Agents (agents.py):

Specialized LLM-powered agents

Each with specific roles and tools

Context sharing between agents

Custom Tools (tools.py):

Travel search using Serper API

Accommodation and dining search

Activities and local insights

📊 Usage Guide
Step 1: Enter Trip Details
Departure city (IATA code)

Destination

Trip duration

Travel style (Beach, Adventure, Culture, etc.)

Budget level

Activity preferences

Step 2: Generate Plan
Click "GENERATE TRAVEL PLAN" to start the AI planning process.

Step 3: Review Results
The system generates:

Destination research

Hotel & restaurant recommendations

Activity suggestions

Budget breakdown

Packing list

Daily itinerary

Step 4: Export Options
Save as text

Email itinerary

Print plan
