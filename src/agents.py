"""Role-specific agents used by the travel-planning workflow."""
import json


class TravelAgents:
    def __init__(self, llm):
        self.llm = llm

    def budget_agent(self, destination, budget, days, places):
        prompt = f"""Return JSON keys: summary, estimated_activity_cost, food_budget,
transport_budget, accommodation_budget, contingency, total_estimated_cost, warnings.
Destination: {destination}; Budget: {budget}; Days: {days}.
Available place data: {json.dumps(places)}
CSV costs are sample estimates, not live prices. Never claim a price is confirmed.
Try to keep the total within budget; explain unrealistic budgets in warnings."""
        return self.llm.ask_for_json("You are a careful travel budget analyst. Return JSON only.", prompt)

    def itinerary_agent(self, destination, days, interests, guide_context, places, budget_result):
        prompt = f"""Return JSON keys: itinerary (a list of day objects with day, morning,
afternoon, evening) and planning_notes.
Destination: {destination}; Days: {days}; Interests: {interests}.
Guide context: {guide_context}
Available places: {json.dumps(places)}
Budget analysis: {json.dumps(budget_result)}
Use only places in the available list. Do not invent opening hours, reservation
availability, or confirmed prices. Return exactly {days} days."""
        return self.llm.ask_for_json("You are an experienced itinerary planner. Return JSON only.", prompt)

    def recommendation_agent(self, destination, interests, guide_context, places):
        prompt = f"""Return JSON keys: recommendations, why_they_fit, practical_tips.
Destination: {destination}; Interests: {interests}.
Available places: {json.dumps(places)}
Guide context: {guide_context}
Recommend only places in the available list. Do not invent prices or schedules."""
        return self.llm.ask_for_json("You are a travel recommendation specialist. Return JSON only.", prompt)

    def evaluator_agent(self, destination, days, budget, budget_result, itinerary, recommendations):
        prompt = f"""Return JSON keys: overall_status, score_out_of_10, issues,
improvement_suggestions.
User request: {destination}, {days} days, budget {budget}.
Budget: {json.dumps(budget_result)}
Itinerary: {json.dumps(itinerary)}
Recommendations: {json.dumps(recommendations)}
Check day count, budget, unsupported claims, missing or conflicting information. Be strict."""
        return self.llm.ask_for_json("You are a strict quality evaluator. Return JSON only.", prompt)
