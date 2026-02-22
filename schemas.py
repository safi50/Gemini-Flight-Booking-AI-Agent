"""
Pydantic schemas for the travel agent application.
"""
from pydantic import BaseModel
from typing import Optional


class PlanStep(BaseModel):
    """Schema for a single step in the flight booking plan."""
    step_name: str


class ExecuteTask(BaseModel):
    """Schema for executing a task in the flight booking process."""
    task_name: str
    task_details: str
    summary: str
    simulated_data: Optional[str] = None


class UserFlightInfo(BaseModel):
    """Schema for user flight information."""
    departure_city: str
    destination_city: str
    departure_date: str
    return_date: Optional[str] = None
    number_of_passengers: int
    class_of_service: str  # economy, business, first class
