"""
AI Travel Agent - Main entry point.

A simple AI-powered travel agent that helps users book flights using Google's Gemini API.
"""
import os
from dotenv import load_dotenv
from agent import TravelAgent
from schemas import UserFlightInfo


def main():
    """Main entry point for the travel agent application."""
    # Load environment variables
    load_dotenv()
    
    api_key = os.getenv("GEMINI_API_KEY")
    model = os.getenv("GEMINI_MODEL", "gemini-2.0-flash-exp")
    
    if not api_key:
        raise ValueError("GEMINI_API_KEY not found in environment variables. Please check your .env file.")
    
    # Sample user flight information
    user_info = UserFlightInfo(
        departure_city="New York",
        destination_city="Los Angeles",
        departure_date="2026-03-15",
        return_date="2026-03-22",
        number_of_passengers=2,
        class_of_service="economy"
    )
    
    # Create and run the travel agent
    agent = TravelAgent(api_key=api_key, model=model)
    agent.run(user_info)


if __name__ == "__main__":
    main()
