# utils/logger.py
"""
Logging utility untuk aplikasi gesture recognition
"""

import logging
import os
from datetime import datetime
from config import LOG_LEVEL, LOG_FORMAT

def setup_logger(name: str) -> logging.Logger:
    """
    Setup logger dengan konfigurasi yang tepat
    """
    # Buat direktori logs jika belum ada
    if not os.path.exists('logs'):
        os.makedirs('logs')
    
    # Setup logger
    logger = logging.getLogger(name)
    logger.setLevel(getattr(logging, LOG_LEVEL))
    
    # Hindari duplikasi handler
    if not logger.handlers:
        # File handler
        log_filename = f"logs/gesture_app_{datetime.now().strftime('%Y%m%d')}.log"
        file_handler = logging.FileHandler(log_filename, encoding='utf-8')
        file_handler.setLevel(logging.DEBUG)
        
        # Console handler
        console_handler = logging.StreamHandler()
        console_handler.setLevel(logging.INFO)
        
        # Formatter
        formatter = logging.Formatter(LOG_FORMAT)
        file_handler.setFormatter(formatter)
        console_handler.setFormatter(formatter)
        
        # Add handlers
        logger.addHandler(file_handler)
        logger.addHandler(console_handler)
    
    return logger