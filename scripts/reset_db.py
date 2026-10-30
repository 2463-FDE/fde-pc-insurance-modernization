from app.config import Settings
from app.seed import seed_database

if __name__ == "__main__":
    settings = Settings.from_env()
    seed_database(settings.database_path, force=True)
    print(f"Reset synthetic database at {settings.database_path}")
