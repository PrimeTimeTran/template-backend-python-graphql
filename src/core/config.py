import os
from dotenv import load_dotenv


def load_environment():
    env_file = os.getenv("ENV_FILE", ".env")
    load_dotenv(os.path.join(os.path.dirname(__file__), f"../../{env_file}"))


def get_env(key: str, default=None):
    return os.getenv(key, default)
