# backend/utils/logger.py
import logging

def get_logger(name: str) -> logging.Logger:
    logger = logging.getLogger(name)
    if not logger.handlers:  # Évite les handlers en double si déjà configuré
        logger.setLevel(logging.DEBUG)

        # Crée un "stream handler" pour afficher dans la console
        handler = logging.StreamHandler()

        # Format des messages de log
        formatter = logging.Formatter(
            "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
        )
        handler.setFormatter(formatter)

        logger.addHandler(handler)

    return logger
