import json
import requests
import os
# FIXED: Changed from crewai_tools to crewai.tools
from crewai.tools import BaseTool
from datetime import datetime


class TravelSearchTool(BaseTool):
    name: str = "Travel Information Search Tool"
    description: str = "Search for travel-related information including destinations, attractions, activities, and local insights"

    def _run(self, query: str) -> str:
        """Search for travel information using Serper API"""
        try:
            url = "https://google.serper.dev/search"
            headers = {
                'X-API-KEY': os.getenv("SERPER_API_KEY"),
                'Content-Type': 'application/json'
            }
            payload = {
                "q": query,
                "gl": "us",
                "hl": "en",
                "num": 10
            }

            response = requests.post(url, headers=headers, json=payload)
            results = response.json()

            # Extract and structure useful information
            extracted_info = {
                "search_query": query,
                "organic_results": [],
                "knowledge_graph": results.get("knowledgeGraph", {}),
                "answer_box": results.get("answerBox", {}),
                "top_sights": [],
                "travel_tips": []
            }

            # Process organic results
            for result in results.get("organic", []):
                if "link" in result and "title" in result:
                    extracted_info["organic_results"].append({
                        "title": result.get("title", ""),
                        "link": result.get("link", ""),
                        "snippet": result.get("snippet", "")
                    })

            # Extract top sights from knowledge graph or organic results
            if "top_sights" in extracted_info["knowledge_graph"]:
                extracted_info["top_sights"] = extracted_info["knowledge_graph"].get(
                    "top_sights", [])

            return json.dumps(extracted_info, ensure_ascii=False, indent=2)

        except Exception as e:
            return json.dumps({"error": str(e), "query": query})


class AccommodationSearchTool(BaseTool):
    name: str = "Accommodation and Dining Search Tool"
    description: str = "Search for hotels, restaurants, and dining options in specific destinations"

    def _run(self, destination: str, budget: str = "medium", hotel_rating: str = "4 star") -> str:
        """Search for accommodations and dining options"""
        try:
            query = f"{hotel_rating} hotels in {destination} for {budget} budget best restaurants"

            url = "https://google.serper.dev/search"
            headers = {
                'X-API-KEY': os.getenv("SERPER_API_KEY"),
                'Content-Type': 'application/json'
            }
            payload = {
                "q": query,
                "gl": "us",
                "hl": "en",
                "num": 15
            }

            response = requests.post(url, headers=headers, json=payload)
            results = response.json()

            # Structure the accommodation and dining information
            accommodation_info = {
                "destination": destination,
                "budget": budget,
                "hotel_rating": hotel_rating,
                "hotels": [],
                "restaurants": [],
                "booking_sites": [
                    {"name": "Booking.com", "url": "https://www.booking.com"},
                    {"name": "Agoda", "url": "https://www.agoda.com"},
                    {"name": "TripAdvisor", "url": "https://www.tripadvisor.com"},
                    {"name": "Airbnb", "url": "https://www.airbnb.com"}
                ]
            }

            # Process results to extract hotels and restaurants
            for result in results.get("organic", []):
                title_lower = result.get("title", "").lower()
                snippet_lower = result.get("snippet", "").lower()

                # Check if it's about hotels
                if any(word in title_lower for word in ["hotel", "resort", "inn", "lodging", "accommodation"]):
                    accommodation_info["hotels"].append({
                        "name": result.get("title", ""),
                        "description": result.get("snippet", ""),
                        "link": result.get("link", "")
                    })

                # Check if it's about restaurants
                elif any(word in title_lower for word in ["restaurant", "dining", "cafe", "eatery", "bistro"]):
                    accommodation_info["restaurants"].append({
                        "name": result.get("title", ""),
                        "description": result.get("snippet", ""),
                        "link": result.get("link", "")
                    })

            # Limit to top results
            accommodation_info["hotels"] = accommodation_info["hotels"][:8]
            accommodation_info["restaurants"] = accommodation_info["restaurants"][:10]

            return json.dumps(accommodation_info, ensure_ascii=False, indent=2)

        except Exception as e:
            return json.dumps({"error": str(e), "destination": destination})


class ActivitiesSearchTool(BaseTool):
    name: str = "Activities and Attractions Search Tool"
    description: str = "Search for activities, attractions, and things to do in specific destinations"

    def _run(self, destination: str, activity_types: str = "") -> str:
        """Search for activities and attractions"""
        try:
            query = f"things to do in {destination} attractions activities {activity_types}"

            url = "https://google.serper.dev/search"
            headers = {
                'X-API-KEY': os.getenv("SERPER_API_KEY"),
                'Content-Type': 'application/json'
            }
            payload = {
                "q": query,
                "gl": "us",
                "hl": "en",
                "num": 20
            }

            response = requests.post(url, headers=headers, json=payload)
            results = response.json()

            activities_info = {
                "destination": destination,
                "activity_types": activity_types,
                "top_attractions": [],
                "activities": [],
                "cultural_experiences": [],
                "outdoor_activities": [],
                "family_activities": []
            }

            # Process knowledge graph for top attractions
            knowledge_graph = results.get("knowledgeGraph", {})
            if "top_sights" in knowledge_graph:
                activities_info["top_attractions"] = knowledge_graph.get(
                    "top_sights", [])

            # Process organic results
            for result in results.get("organic", []):
                title = result.get("title", "")
                snippet = result.get("snippet", "")
                link = result.get("link", "")

                activity_item = {
                    "name": title,
                    "description": snippet,
                    "link": link
                }

                # Categorize activities
                title_lower = title.lower()
                snippet_lower = snippet.lower()

                if any(word in title_lower for word in ["museum", "gallery", "historical", "cultural", "heritage"]):
                    activities_info["cultural_experiences"].append(
                        activity_item)
                elif any(word in title_lower for word in ["hiking", "trekking", "adventure", "safari", "wildlife", "park"]):
                    activities_info["outdoor_activities"].append(activity_item)
                elif any(word in title_lower for word in ["family", "kids", "children", "fun park", "zoo", "aquarium"]):
                    activities_info["family_activities"].append(activity_item)
                else:
                    activities_info["activities"].append(activity_item)

            return json.dumps(activities_info, ensure_ascii=False, indent=2)

        except Exception as e:
            return json.dumps({"error": str(e), "destination": destination})


class LocalInsightsTool(BaseTool):
    name: str = "Local Insights and Tips Tool"
    description: str = "Search for local insights, cultural tips, weather, transportation, and safety information"

    def _run(self, destination: str) -> str:
        """Search for local insights and practical information"""
        try:
            queries = [
                f"{destination} local culture customs etiquette",
                f"{destination} weather best time to visit climate",
                f"{destination} transportation getting around",
                f"{destination} safety tips travel advisory",
                f"{destination} local food cuisine must try dishes"
            ]

            all_insights = {
                "destination": destination,
                "culture_and_etiquette": "",
                "weather_and_seasons": "",
                "transportation": "",
                "safety": "",
                "local_food": "",
                "practical_tips": []
            }

            for query in queries:
                url = "https://google.serper.dev/search"
                headers = {
                    'X-API-KEY': os.getenv("SERPAPI_KEY"),
                    'Content-Type': 'application/json'
                }
                payload = {
                    "q": query,
                    "gl": "us",
                    "hl": "en",
                    "num": 5
                }

                response = requests.post(url, headers=headers, json=payload)
                results = response.json()

                # Extract snippets from results
                snippets = []
                for result in results.get("organic", []):
                    if "snippet" in result:
                        snippets.append(result["snippet"])

                # Categorize based on query
                if "culture" in query:
                    all_insights["culture_and_etiquette"] = " ".join(
                        snippets[:3])
                elif "weather" in query:
                    all_insights["weather_and_seasons"] = " ".join(
                        snippets[:3])
                elif "transportation" in query:
                    all_insights["transportation"] = " ".join(snippets[:3])
                elif "safety" in query:
                    all_insights["safety"] = " ".join(snippets[:3])
                elif "food" in query:
                    all_insights["local_food"] = " ".join(snippets[:3])

            return json.dumps(all_insights, ensure_ascii=False, indent=2)

        except Exception as e:
            return json.dumps({"error": str(e), "destination": destination})
