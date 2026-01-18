from crewai import Crew, Process
from agents import (
    create_travel_researcher,
    create_itinerary_planner,
    create_accommodation_specialist,
    create_budget_analyst,
    create_packing_specialist
)
from tasks import (
    create_research_task,
    create_accommodation_task,
    create_activities_task,
    create_itinerary_task,
    create_budget_task,
    create_packing_task
)


class TravelPlanningCrew:
    def __init__(self, destination, num_days, travel_theme, activity_preferences, budget, hotel_rating):
        self.destination = destination
        self.num_days = num_days
        self.travel_theme = travel_theme
        self.activity_preferences = activity_preferences
        self.budget = budget
        self.hotel_rating = hotel_rating

    def run(self):
        # Create tasks
        research_task = create_research_task(
            destination=self.destination,
            num_days=self.num_days,
            travel_theme=self.travel_theme,
            activity_preferences=self.activity_preferences,
            budget=self.budget
        )

        accommodation_task = create_accommodation_task(
            destination=self.destination,
            travel_theme=self.travel_theme,
            budget=self.budget,
            hotel_rating=self.hotel_rating,
            num_days=self.num_days,
            activity_preferences=self.activity_preferences
        )

        activities_task = create_activities_task(
            destination=self.destination,
            travel_theme=self.travel_theme,
            activity_preferences=self.activity_preferences,
            num_days=self.num_days
        )

        budget_task = create_budget_task(
            destination=self.destination,
            num_days=self.num_days,
            budget=self.budget,
            travel_theme=self.travel_theme,
            activity_preferences=self.activity_preferences
        )

        packing_task = create_packing_task(
            destination=self.destination,
            num_days=self.num_days,
            travel_theme=self.travel_theme,
            activity_preferences=self.activity_preferences
        )

        itinerary_task = create_itinerary_task(
            destination=self.destination,
            num_days=self.num_days,
            travel_theme=self.travel_theme,
            activity_preferences=self.activity_preferences,
            budget=self.budget
        )

        # Set up task dependencies
        accommodation_task.context = [research_task]
        activities_task.context = [research_task]
        budget_task.context = [research_task,
                               accommodation_task, activities_task]
        packing_task.context = [research_task, activities_task]
        itinerary_task.context = [
            research_task, accommodation_task, activities_task, budget_task]

        # Create and run crew
        crew = Crew(
            agents=[
                create_travel_researcher(),
                create_accommodation_specialist(),
                create_itinerary_planner(),
                create_budget_analyst(),
                create_packing_specialist()
            ],
            tasks=[
                research_task,
                accommodation_task,
                activities_task,
                budget_task,
                packing_task,
                itinerary_task
            ],
            process=Process.sequential,
            verbose=True,
            memory=True
        )

        result = crew.kickoff()
        return result
