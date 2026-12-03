"""Creates a .env file with a freshly generated SECRET_KEY."""
from pathlib import Path

from django.core.management.utils import get_random_secret_key

BASE_DIR = Path(__file__).resolve().parent
env_path = BASE_DIR / ".env"
example_path = BASE_DIR / ".env.example"


if env_path.exists():
    print(".env already exists, nothing to do.")
else:
    content = example_path.read_text().replace("change-me", get_random_secret_key())
    env_path.write_text(content)
    print(".env created with a new SECRET_KEY.")