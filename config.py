import os
from dotenv import load_dotenv

load_dotenv()

# OpenAI Configuration
#OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
#MODEL_NAME = "gpt-4o-mini"

# Grok Configuration
#GROK_API_KEY = os.getenv("GROK_API_KEY")
#MODEL_NAME = "grok-2-latest"

# Gemini Configuration
#GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
#MODEL_NAME = "gemini-2.0-flash"

# xAI base URL
#GROK_BASE_URL = "https://api.x.ai/v1"


HF_API_KEY = os.getenv("HF_API_KEY")
MODEL_NAME = "meta-llama/Meta-Llama-3-8B-Instruct"

MIN_QUESTIONS = 3
MAX_QUESTIONS = 20