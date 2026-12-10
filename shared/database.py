from langgraph.checkpoint.postgres.aio import AsyncPostgresSaver
from psycopg import AsyncConnection
from psycopg.rows import DictRow, dict_row
from psycopg_pool import AsyncConnectionPool

from shared.config import settings


class DatabaseManager:
    def __init__(self) -> None:
        self.db_url = settings.DATABASE_URL.replace(
            "postgresql+asyncpg://", "postgresql://"
        )
        self.pool: AsyncConnectionPool[AsyncConnection[DictRow]] | None = None

    async def initialize(self) -> None:
        self.pool = AsyncConnectionPool(
            conninfo=self.db_url,
            max_size=settings.MAX_POOL_SIZE,
            open=False,
            kwargs={
                "autocommit": True,
                "row_factory": dict_row,
            },
        )
        await self.pool.open()

        async with self.pool.connection() as conn:
            saver = AsyncPostgresSaver(conn)
            await saver.setup()

    def get_pool(self) -> AsyncConnectionPool[AsyncConnection[DictRow]]:
        if not self.pool:
            raise RuntimeError("DatabaseManager.initialize()가 먼저 호출되어야 합니다.")
        return self.pool

    async def close(self) -> None:
        if self.pool:
            await self.pool.close()

    def get_checkpointer(self, conn: AsyncConnection[DictRow]) -> AsyncPostgresSaver:
        return AsyncPostgresSaver(conn)


db_manager = DatabaseManager()
