**GitHub Repository:** [orco-agentic-studio] (https://github.com/tunaergen/orco-agentic-studio)

# Orco - Agentic Indie Game Studio

## Overview
Orco is a simulated agentic indie game studio built in Python. The studio is developing a 2D visual-novel detective game where player decisions are logged into a "Decision Journal" that influences the game's ending. 

This system demonstrates Object-Oriented Programming (OOP) principles by orchestrating six distinct AI agents to evaluate a feature request from multiple perspectives.

## Architecture & Agents
The system uses a Facade/Orchestrator pattern (`orchestrator.py`) to pass the output of one agent to the next in a sequential pipeline:
1. Game Designer - Defines mechanics and content requirements.
2. Programmer - Evaluates technical feasibility and estimates effort.
3. Art & UI Designer - Estimates asset requirements and visual risks.
4. Marketing & Community Manager - Plans communication and marketing channels.
5. CEO / Producer - Evaluates strategic priority and makes the final decision.
6. QA Specialist - Determines test cases and release readiness.

## Model Selection & Justification
The project originally utilized OpenAI and Gemini. However, due to API rate limits and server overload issues, the architecture was adapted for robustness:
- **Groq:** Used for 5 agents due to its extremely low latency and high throughput.
- **OpenRouter:** Used for the CEO agent to maintain a multi-provider architecture and preserve its daily free-tier quota for the final decision-making node.

## OOP Principles Demonstrated
- **Encapsulation:** The `Agent` base class uses private attributes (`_name`, `_model`, `_system_prompt`).
- **Inheritance:** All six role-specific agents inherit from the base `Agent` class.
- **Polymorphism:** Each agent overrides the `respond()` method to implement its specific API logic.
- **Facade Pattern:** The `Orchestrator` class acts as a Facade, simplifying complex agent interactions.

## Installation
1. Clone this repository.
2. Create a virtual environment:
   python -m venv .venv
   source .venv/bin/activate  (On Windows: .venv\Scripts\activate)
3. Install dependencies:
   pip install -r requirements.txt
4. Set up environment variables:
   Copy `.env.example` to `.env` and add your API keys for GROQ_API_KEY and OPENROUTER_API_KEY.

## Usage
Run the main simulation from the terminal:
python main.py

The output will be printed to the console and simultaneously saved to `log.txt`.
