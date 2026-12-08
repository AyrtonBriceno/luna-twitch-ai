import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

TWITCH_TOKEN = os.getenv("TWITCH_TOKEN")
TWITCH_CHANNEL = os.getenv("TWITCH_CHANNEL", "your_twitch_channel")

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

generation_config = {
    "temperature": float(os.getenv("LLM_TEMPERATURE", "0.8")),
}