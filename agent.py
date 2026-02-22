"""
AI Travel Agent - Main agent logic for flight booking.
"""
import os
import json
from typing import List
from google import genai
from google.genai import types
from schemas import PlanStep, ExecuteTask, UserFlightInfo
from pydantic import BaseModel


class TravelAgent:
    """AI-powered travel agent for flight booking."""
    
    def __init__(self, api_key: str, model: str):
        """
        Initialize the travel agent.
        
        Args:
            api_key: Gemini API key
            model: Gemini model name
        """
        self.client = genai.Client(api_key=api_key)
        self.chat = self.client.chats.create(model=model)
        self._initialize_agent()
    
    def _initialize_agent(self):
        """Initialize the agent with its goal and capabilities."""
        goal = """
You are a helpful assistant that helps users book flights. You will get the user information:
- Departure city
- Destination city
- Departure date
- Return date (if applicable)
- Number of passengers
- Class of service (economy, business, first class)

Going forward, I will ask you to create a plan to book a flight based on the above information. 
Once you have all the information, you will provide the user with a summary of their flight details 
and ask if they would like to proceed with the booking.
"""
        response = self.chat.send_message(types.Part.from_text(text=goal))
        print(f"Agent initialized: {response.text}\n")
    
    def _call_model(self, prompt: str, schema: type[BaseModel]):
        """
        Call the Gemini model with a structured schema.
        
        Args:
            prompt: The prompt to send to the model
            schema: Pydantic schema for the response
            
        Returns:
            Parsed JSON response
        """
        response = self.chat.send_message(
            types.Part.from_text(text=prompt),
            config=types.GenerateContentConfig(
                response_schema=schema,
                response_mime_type="application/json",
                system_instruction="Your response should only be the JSON object that adheres to the provided schema. Do not include any explanations or additional text."
            )
        )
        return json.loads(response.text)
    
    def create_plan(self) -> List[str]:
        """
        Create a step-by-step plan for booking the flight.
        
        Returns:
            List of step names
        """
        print("Creating flight booking plan...\n")
        plan_prompt = """
Based on the goal of booking a flight and the user information provided, create a step-by-step plan 
to achieve this goal. Each step should be clear and actionable.
"""
        plans = self._call_model(plan_prompt, list[PlanStep])
        steps = [plan.get("step_name", "") for plan in plans if "step_name" in plan]
        
        print("📋 Plan created:")
        for i, step in enumerate(steps, 1):
            print(f"  {i}. {step}")
        print()
        
        return steps
    
    def execute_step(self, step: str):
        """
        Execute a single step in the flight booking process.
        
        Args:
            step: The step name to execute
        """
        action_prompt = f"""
You are now executing the following step in the flight booking process: {step}. 
Please perform the necessary actions to complete this step. Create simulated data if necessary 
to demonstrate the completion of the task. Once you have completed the step, provide a summary 
of what was done and any relevant details. If there is any simulated data, include that in your 
response as well.
"""
        response = self._call_model(action_prompt, ExecuteTask)
        
        print(f"✓ Task: {response['task_name']}")
        print(f"  Details: {response['task_details']}")
        print(f"  Summary: {response['summary']}")
        if response.get('simulated_data'):
            print(f"  Data: {response['simulated_data']}")
        print("-" * 60)
    
    def run(self, user_info: UserFlightInfo):
        """
        Run the complete flight booking process.
        
        Args:
            user_info: User flight information
        """
        print("=" * 60)
        print("🛫 AI TRAVEL AGENT - Flight Booking System")
        print("=" * 60)
        print(f"\nUser Information:")
        print(f"  From: {user_info.departure_city}")
        print(f"  To: {user_info.destination_city}")
        print(f"  Departure: {user_info.departure_date}")
        if user_info.return_date:
            print(f"  Return: {user_info.return_date}")
        print(f"  Passengers: {user_info.number_of_passengers}")
        print(f"  Class: {user_info.class_of_service}")
        print()
        
        # Create plan
        steps = self.create_plan()
        
        # Execute each step
        print("Executing steps...\n")
        for step in steps:
            self.execute_step(step)
        
        print("\n✅ All steps executed successfully. Flight booking complete!")
        print("=" * 60)
