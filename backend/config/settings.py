from dotenv import load_dotenv
import os

load_dotenv()


class Settings:

    APP_NAME = "Resume Intelligence Platform"

    API_TIMEOUT = int(
        os.getenv("API_TIMEOUT", "300")
    )

    MAX_UPLOAD_SIZE_MB = int(
        os.getenv("MAX_UPLOAD_SIZE_MB", "10")
    )

    LOG_LEVEL = os.getenv(
        "LOG_LEVEL",
        "INFO"
    )

    DEFAULT_MODEL = os.getenv(
        "DEFAULT_MODEL",
        "gpt-4o-mini"
    )


settings = Settings()
