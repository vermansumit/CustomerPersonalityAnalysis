import logging
from .config import settings

logger = logging.getLogger('customer_personality')
logger.setLevel(settings.LOG_LEVEL)
handler = logging.StreamHandler()
fmt = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
handler.setFormatter(fmt)
if not logger.handlers:
    logger.addHandler(handler)
