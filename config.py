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

MAX_EXECUTION_TIME_SECONDS = 60

MODEL_TOKEN_BUDGETS = {
    LIGHT_MODEL: 512,
    MEDIUM_MODEL: 1024,
    HEAVY_MODEL: 2048
}
# Prompt token estimation safety settings

PROMPT_TOKEN_SAFETY_MARGIN = 128
PROMPT_BYTES_PER_TOKEN = 2

# Persistent Execution History

DATABASE_PATH = BASE_DIR / "data" / "neuroroute.db"

ENABLE_EXECUTION_HISTORY = True

# Advanced Self-Optimization

ENABLE_HISTORICAL_ROUTING = True
MIN_HISTORY_SAMPLES = 5
MIN_HISTORICAL_ACCEPTANCE = 0.90

ENABLE_AI_PLANNING = True
AI_PLANNER_MAX_TOKENS = 512

ENABLE_PARALLEL_EXECUTION = True
MAX_PARALLEL_WORKERS = 3

ENABLE_RESPONSE_CACHE = True
CACHE_MAX_ENTRIES = 100
CACHE_TTL_SECONDS = 3600

ENABLE_SEMANTIC_RETRIEVAL = True
EMBEDDING_MODEL = "all-MiniLM-L6-v2"

KEYWORD_RETRIEVAL_WEIGHT = 0.4
SEMANTIC_RETRIEVAL_WEIGHT = 0.6

# Multimodal inference configuration

ENABLE_MULTIMODAL = True

VISION_MODEL = MEDIUM_MODEL

AUDIO_MODEL = "whisper-large-v3-turbo"

ACCURATE_AUDIO_MODEL = "whisper-large-v3"

VISION_MAX_TOKENS = 512

MAX_IMAGE_SIZE_MB = 10

MAX_IMAGE_DIMENSION = 1280

MAX_AUDIO_SIZE_MB = 20

SUPPORTED_IMAGE_FORMATS = (
    ".jpg",
    ".jpeg",
    ".png",
    ".webp"
)

SUPPORTED_AUDIO_FORMATS = (
    ".wav",
    ".mp3",
    ".m4a",
    ".flac",
    ".ogg",
    ".webm"
)

# Multimodal execution budgets

VISION_TOTAL_TOKEN_RESERVE = 2048

MAX_MULTIMODAL_CALLS = 1

MAX_AUDIO_DURATION_SECONDS = 120

# Budget-aware execution optimization

ENABLE_VERIFICATION_RESERVATION = True

VERIFICATION_TOKEN_RESERVE = 1800

VERIFICATION_COMPLETION_RESERVE = 512

VERIFICATION_CALL_RESERVE = 1

MIN_REFINEMENT_TOKENS = 512

RESPONSE_WORD_LIMITS = {
    LIGHT_MODEL: 100,
    MEDIUM_MODEL: 180,
    HEAVY_MODEL: 300
}