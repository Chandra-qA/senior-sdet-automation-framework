from config.logging_config import get_logger

logger = get_logger(__name__)

logger.debug("Debug message")
logger.info("Automation framework started")
logger.warning("Warning message")
logger.error("Error message")
logger.critical("Critical message")