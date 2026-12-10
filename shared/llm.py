from langchain.chat_models import BaseChatModel, init_chat_model

from .config import settings


def get_llm() -> BaseChatModel:
    return init_chat_model(
        model_provider=settings.MODEL_PROVIDER,
        model=settings.MODEL,
        resoning_effort=settings.RESONING_EFFORT,
        api_key=settings.OPENAI_API_KEY,
    )
