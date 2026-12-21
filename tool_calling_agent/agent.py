from google.adk.agents import LlmAgent
from google.adk.models.lite_llm import LiteLlm
from google.adk.tools import google_search
import os


custom_model = LiteLlm(
    model=f"openai/{os.getenv('CUSTOM_MODEL_NAME')}",
    api_base=os.getenv("CUSTOM_API_BASE_URL"),
    api_key=os.getenv("CUSTOM_API_KEY"),
)


def get_weather(city: str) -> dict:
    """Get the current weather for a city."""

    # Replace with an actual weather API call
    return {
        "city": city,
        "temperature": 28,
        "condition": "Sunny",
    }


def calculate_sum(a: int, b: int) -> dict:
    """Calculate the sum of two numbers."""

    return {"result": a + b}


search_agent = LlmAgent(
    name="search_agent",
    model=custom_model,
    instruction="Help users with calculations and weather information.",
    tools=[google_search, calculate_sum],
)
