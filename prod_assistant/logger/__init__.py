from .custom_logger import CustomLogger

# Shared structured logger, imported as: from logger import GLOBAL_LOGGER as log
GLOBAL_LOGGER = CustomLogger().get_logger("prod_assistant")
