from google.adk.agents import LlmAgent
from google.adk.models.lite_llm import LiteLlm
import os
import google.adk.types as types

custom_model = LiteLlm(
    model=f"openai/{os.getenv('CUSTOM_MODEL_NAME')}",
    api_base=os.getenv("CUSTOM_API_BASE_URL"),
    api_key=os.getenv("CUSTOM_API_KEY"),
)

root_agent = LlmAgent(
    name="brainpowa",
    model=custom_model,
    instruction="You are a helpful AI assistant. Answer clearly and concisely.",
    generate_content_config=types.GenerateContentConfig(max_output_tokens=50),
)
