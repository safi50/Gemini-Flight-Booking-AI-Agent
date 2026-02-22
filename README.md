# AI Travel Agent

A simple AI-powered travel agent that helps users book flights using Google's Gemini API. This project demonstrates how to build an autonomous agent that creates plans and executes tasks using structured outputs.

## Features

- **Intelligent Planning**: Automatically creates a step-by-step plan for flight booking
- **Task Execution**: Executes each step with simulated data
- **Structured Output**: Uses Pydantic schemas for type-safe responses
- **Simple & Clean**: No frameworks, just straightforward Python code

## Prerequisites

- Python 3.10 or higher
- Google Gemini API key ([Get one here](https://ai.google.dev/))

## Installation

1. Clone the repository:
```bash
git clone <your-repo-url>
cd prep
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set up environment variables:
```bash
cp .env.example .env
```

4. Edit `.env` and add your Gemini API key:
```
GEMINI_API_KEY=your_actual_api_key_here
GEMINI_MODEL=gemini-2.0-flash-exp
```

## Usage

Run the travel agent with the sample data:

```bash
python main.py
```

### Custom Flight Information

Edit `main.py` to customize the flight details:

```python
user_info = UserFlightInfo(
    departure_city="New York",
    destination_city="Los Angeles",
    departure_date="2026-03-15",
    return_date="2026-03-22",
    number_of_passengers=2,
    class_of_service="economy"  # Options: economy, business, first class
)
```

## Project Structure

```
.
├── agent.py           # Main travel agent logic
├── schemas.py         # Pydantic data models
├── main.py           # Entry point with sample data
├── requirements.txt  # Python dependencies
├── .env.example      # Environment variables template
├── .gitignore        # Git ignore rules
└── README.md         # This file
```

## How It Works

1. **Initialization**: The agent initializes with its goal and capabilities
2. **Planning**: Creates a step-by-step plan based on user flight information
3. **Execution**: Executes each step sequentially with simulated data
4. **Completion**: Provides a summary of the booking process

## Example Output

```
============================================================
🛫 AI TRAVEL AGENT - Flight Booking System
============================================================

User Information:
  From: New York
  To: Los Angeles
  Departure: 2026-03-15
  Return: 2026-03-22
  Passengers: 2
  Class: economy

Creating flight booking plan...

📋 Plan created:
  1. Search for available flights
  2. Compare prices and options
  3. Select best flight
  4. Enter passenger details
  5. Process payment
  6. Send confirmation

Executing steps...

✓ Task: Search for available flights
  Details: Searching flight database...
  Summary: Found 15 available flights
  Data: [Flight details...]
------------------------------------------------------------
...
```

## Technologies Used

- **[Google Gemini API](https://ai.google.dev/)**: LLM for intelligent planning and execution
- **[Pydantic](https://docs.pydantic.dev/)**: Data validation and schema enforcement
- **[python-dotenv](https://github.com/theskumar/python-dotenv)**: Environment variable management

## Limitations

- This is a demonstration project with simulated data
- No actual flight booking or payment processing
- No persistent storage of bookings

## Contributing

Feel free to fork this project and submit pull requests for any improvements!

## License

MIT License - feel free to use this code for your own projects.

## Acknowledgments

Built with Google's Gemini API to demonstrate autonomous agent capabilities.
