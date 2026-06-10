import sys

from src.logger.logger import logger
from src.exception.exception import CustomException


try:
    
    logger.info("Testing Logger Started")

    a = 10
    b = 0

    result = a / b

except Exception as e:

    logger.error("Exception Occurred")

    raise CustomException(e, sys)