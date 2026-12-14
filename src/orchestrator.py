"""Coordinate retrieval and the specialist agents."""
from .agents import TravelAgents


class TravelPlanner:
    def __init__(self, llm, places_frame, retriever):
        self.agents = TravelAgents(llm)
        self.places_frame = places_frame
        self.retriever = retriever

    def run(self, destination: str, budget: float, days: int, interests: str) -> dict:
        destination = destination.strip()
        interests = interests.strip()
        if not destination:
            raise ValueError("Enter a destination.")
        if budget <= 0:
            raise ValueError("Budget must be greater than zero.")
        if days < 1 or days > 30:
            raise ValueError("Number of days must be between 1 and 30.")
        city_rows = self.places_frame[
            self.places_frame["city"].str.casefold() == destination.casefold()
        ]
        places = city_rows.to_dict(orient="records")
        if not places:
            supported = ", ".join(sorted(self.places_frame["city"].unique()))
            raise ValueError(f"No sample places found for {destination}. Available cities: {supported}.")

        guide_parts = self.retriever.search(f"{destination} travel {interests}")
        guide_context = "\n".join(guide_parts) or "No matching guide text found."

        budget_result = self.agents.budget_agent(destination, budget, days, places)
        itinerary = self.agents.itinerary_agent(
            destination, days, interests, guide_context, places, budget_result
        )
        recommendations = self.agents.recommendation_agent(
            destination, interests, guide_context, places
        )
        evaluation = self.agents.evaluator_agent(
            destination, days, budget, budget_result, itinerary, recommendations
        )
        return {
            "destination": destination,
            "budget": budget,
            "days": days,
            "interests": interests,
            "retrieved_data": {
                "guide_context": guide_context,
                "available_places": places,
                "retrieval_method": "Sentence Transformers embeddings + FAISS cosine similarity",
            },
            "budget_analysis": budget_result,
            "itinerary": itinerary,
            "recommendations": recommendations,
            "evaluation": evaluation,
        }
