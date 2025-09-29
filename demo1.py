import logging
 
logging.basicConfig(level=logging.INFO,
                   format="%(asctime)s - %(levelname)s - %(message)s")
 
logging.info("Application started")
logging.info("Loading configuration...")
logging.info("Configuration loaded successfully")
logging.warning("Something looks odd, continuing anyway")
logging.error("An error occurred while connecting to database")
logging.critical("System crash!!!")