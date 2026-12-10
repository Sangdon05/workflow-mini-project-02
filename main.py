from contextlib import asynccontextmanager

from fastapi import FastAPI

from wiring import initialize_infra, shutdown_infra


@asynccontextmanager
async def lifespan(app: FastAPI):
    await initialize_infra()
    yield
    await shutdown_infra()


app = FastAPI(
    title="이력서/포트폴리오 자동 검토",
    version="0.2.0",
    lifespan=lifespan,
)
