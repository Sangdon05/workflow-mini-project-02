from shared.database import db_manager


async def initialize_infra() -> None:
    await db_manager.initialize()


async def shutdown_infra() -> None:
    await db_manager.close()
