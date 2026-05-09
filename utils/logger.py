from loguru import logger

logger.add(
    "logs/system.log",
    rotation="10 MB",
    level="INFO"
)

logger.info("Logger initialized successfully")