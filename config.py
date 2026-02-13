import os
from dotenv import load_dotenv

load_dotenv()

NVIDIA_API_KEY = os.getenv("NVIDIA_API_KEY", "")
NVIDIA_BASE_URL = "https://integrate.api.nvidia.com/v1"

# 5 model config
MODELS = {
    "minimax": {
        "id": "minimaxai/minimax-m2.1",
        "name": "MiniMax M2.1",
        "max_tokens": 4096,
        "temperature": 0.7,
        "top_p": 0.95,
        "has_thinking": True,
        "extra_body": None,
        "color": "#00e5ff",
        "icon": "🧠",
    },
    "stepfun": {
        "id": "stepfun-ai/step-3.5-flash",
        "name": "Step 3.5 Flash",
        "max_tokens": 16384,
        "temperature": 1.0,
        "top_p": 0.9,
        "has_thinking": False,
        "extra_body": None,
        "color": "#a78bfa",
        "icon": "⚡",
    },
    "glm": {
        "id": "z-ai/glm4.7",
        "name": "GLM 4.7",
        "max_tokens": 16384,
        "temperature": 1.0,
        "top_p": 1.0,
        "has_thinking": False,
        "extra_body": {"chat_template_kwargs": {"enable_thinking": False, "clear_thinking": True}},
        "color": "#f59e0b",
        "icon": "🔶",
    },
    "deepseek": {
        "id": "nvidia/nemotron-3-nano-30b-a3b",
        "name": "Nemotron 3 Nano",
        "max_tokens": 16384,
        "temperature": 1.0,
        "top_p": 1.0,
        "has_thinking": True,
        "extra_body": {"reasoning_budget": 16384, "chat_template_kwargs": {"enable_thinking": True}},
        "color": "#10b981",
        "icon": "🌊",
    },
    "qwen": {
        "id": "qwen/qwen3-next-80b-a3b-instruct",
        "name": "Qwen3 Next 80B",
        "max_tokens": 4096,
        "temperature": 0.6,
        "top_p": 0.7,
        "has_thinking": False,
        "extra_body": None,
        "color": "#ec4899",
        "icon": "🔮",
    },
}

MODEL_KEYS = list(MODELS.keys())

COLLECTION_INTERVAL_MINUTES = int(os.getenv("COLLECTION_INTERVAL_MINUTES", "30"))
MAX_NEWS_PER_RUN = int(os.getenv("MAX_NEWS_PER_RUN", "25"))

SEARXNG_URL = os.getenv("SEARXNG_URL", "http://searxng-pwcsc8ow08oks0ggokwoo8ww.77.42.68.4.sslip.io")

DATA_DIR = os.path.join(os.path.dirname(__file__), "data")

# Model bazli ayri DB dosyalari
DB_PATHS = {
    "minimax": os.path.join(DATA_DIR, "minimax_db.json"),
    "stepfun": os.path.join(DATA_DIR, "stepfun_db.json"),
    "glm": os.path.join(DATA_DIR, "glm_db.json"),
    "deepseek": os.path.join(DATA_DIR, "nemotron_db.json"),
    "qwen": os.path.join(DATA_DIR, "qwen_db.json"),
}

# Eski uyumluluk
DB_PATH = os.path.join(DATA_DIR, "news_db.json")
