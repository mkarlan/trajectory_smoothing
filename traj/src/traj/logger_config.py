#!/usr/bin/env python
"""
Logger configuration module to replace ROS logging
"""
import logging
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Get log level from environment or default to INFO
LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO').upper()

# Configure logging
logging.basicConfig(
    level=getattr(logging, LOG_LEVEL, logging.INFO),
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)

# Create module logger
logger = logging.getLogger(__name__)

def get_logger(name):
    """Get a logger instance for a module"""
    return logging.getLogger(name)

