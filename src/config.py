#نویسنده:علیرضا قادری 
#پروژه:دفترچه تلفن

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATABASE_URL = f"sqlite+aiosqlite:///{BASE_DIR}/phonebook.db"

APP_TITLE = "Phonebook API"
APP_DESCRIPTION = "Management,search"
APP_VERSION = "1.0.0"
DEBUG = True