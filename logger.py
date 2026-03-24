import logging

logging.basicConfig(
    filename='calender.log', 
    filemode='a', 
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger()