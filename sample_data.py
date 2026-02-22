"""
Sample flight data examples for the travel agent.

This file contains example data that can be used to test the travel agent
with different scenarios.
"""
from schemas import UserFlightInfo


# Example 1: Round-trip domestic flight
domestic_roundtrip = UserFlightInfo(
    departure_city="New York",
    destination_city="Los Angeles",
    departure_date="2026-03-15",
    return_date="2026-03-22",
    number_of_passengers=2,
    class_of_service="economy"
)

# Example 2: One-way international flight
international_oneway = UserFlightInfo(
    departure_city="San Francisco",
    destination_city="Tokyo",
    departure_date="2026-04-10",
    return_date=None,
    number_of_passengers=1,
    class_of_service="business"
)

# Example 3: Family vacation
family_vacation = UserFlightInfo(
    departure_city="Chicago",
    destination_city="Orlando",
    departure_date="2026-07-01",
    return_date="2026-07-15",
    number_of_passengers=4,
    class_of_service="economy"
)

# Example 4: Business trip with premium service
business_trip = UserFlightInfo(
    departure_city="Boston",
    destination_city="London",
    departure_date="2026-05-20",
    return_date="2026-05-27",
    number_of_passengers=1,
    class_of_service="first class"
)

# Example 5: Weekend getaway
weekend_getaway = UserFlightInfo(
    departure_city="Seattle",
    destination_city="Las Vegas",
    departure_date="2026-06-05",
    return_date="2026-06-07",
    number_of_passengers=2,
    class_of_service="economy"
)
