import logging
 
logging.basicConfig(filename="applog.log",
                    filemode="w",
                    level=logging.INFO,
                    format="%(asctime)s - %(levelname)s - %(message)s")
 
logging.info("Application started successfully.")
logging.warning("A non-critical issue occurred.")
logging.error("An unhandled exception was found.")