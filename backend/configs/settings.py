from pathlib import Path
from secrets import token_urlsafe

ROOT = Path(__file__).resolve().parents[2]
ARCHIVE = ROOT / "web" / "archive"
SECRET_KEY = token_urlsafe()
DEBUG = True
ALLOWED_HOSTS = ["localhost", "127.0.0.1", "[::1]"]
ROOT_URLCONF = "configs.urls"
INSTALLED_APPS = ["configs"]
TEMPLATES = [{
    "BACKEND": "django.template.backends.django.DjangoTemplates",
    "DIRS": [ROOT / "web" / "templates"],
}]
