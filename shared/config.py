import os

from dotenv import load_dotenv

load_dotenv()


# TODO: 환경 설정 파일 설정 필요
class Settings:
    OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY", "")
    MODEL_PROVIDER: str = os.getenv("MODEL_PROVIDER", "openai")
    MODEL: str = os.getenv("MODEL", "gpt-6-luna")
    RESONING_EFFORT: str = os.getenv("RESONING_EFFORT", "low")

    DATABASE_URL: str = os.getenv("DATABASE_URL", "")
    MAX_POOL_SIZE: int = int(os.getenv("MAX_POOL_SIZE", "20"))


settings = Settings()
