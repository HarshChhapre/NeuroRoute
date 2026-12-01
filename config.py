# Setting	Meaning
# LIGHT_MODEL	Model for simpler tasks
# MEDIUM_MODEL	Model for intermediate tasks
# HEAVY_MODEL	Model for complex tasks
# MAX_TOKENS	Maximum generated tokens per request
# TEMPERATURE	Controls response randomness
# MAX_ESCALATIONS	Maximum permitted escalation attempts
# MAX_TOTAL_TOKENS	Proposed total token budget
# CONFIDENCE_THRESHOLD	Proposed verification threshold
# What is a provider?
# A provider is a reusable module that handles communication with an AI service.
#
# Instead of writing Groq API connection code in every file, we will write it once and reuse it throughout NeuroRoute.
import os
from pathlib import Path
from dotenv import load_dotenv

# Project directory
BASE_DIR = Path(__file__).resolve().parent

# Load environment variables
load_dotenv(BASE_DIR / ".env")

# API credentials
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# Available AI models
LIGHT_MODEL = "openai/gpt-oss-20b"
MEDIUM_MODEL = "qwen/qwen3.8-27b"
HEAVY_MODEL = "openai/gpt-oss-120b"

# Inference settings
MAX_TOKENS = 1024
TEMPERATURE = 0.3

# Computational budget
MAX_ESCALATIONS = 2
MAX_TOTAL_TOKENS = 6000

# Verification settings
CONFIDENCE_THRESHOLD = 0.80
CONFIDENCE_MODEL = LIGHT_MODEL
CONFIDENCE_MAX_TOKENS = 512
# Computational Budget Configuration

DEFAULT_COMPLETION_BUDGET = 6000

MIN_COMPLETION_TOKENS = 128

MAX_MODEL_CALLS = 6

MAX_REFINEMENTS = 1

MAX_EXECUTION_TIME_SECONDS = 30

MODEL_TOKEN_BUDGETS = {
    LIGHT_MODEL: 512,
    MEDIUM_MODEL: 1024,
    HEAVY_MODEL: 2048
}
# Prompt token estimation safety settings

PROMPT_TOKEN_SAFETY_MARGIN = 128
PROMPT_BYTES_PER_TOKEN = 2