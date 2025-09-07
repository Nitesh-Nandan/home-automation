"""
Configuration file for Tuya API client
"""

import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Tuya API Configuration
# Get these from your Tuya IoT Platform project
TUYA_CONFIG = {
    "client_id": os.getenv("TUYA_CLIENT_ID", "your_client_id_here"),  # Your Access ID
    "client_secret": os.getenv("TUYA_CLIENT_SECRET", "your_client_secret_here"),  # Your Access Secret
    "device_id": os.getenv("TUYA_DEVICE_ID", "your_device_id_here"),  # Your device ID
    "base_url": os.getenv("TUYA_BASE_URL", "https://openapi.tuyain.com"),  # India data center
    # Alternative data centers:
    # "https://openapi.tuyaeu.com"  # Europe
    # "https://openapi.tuyaus.com"  # America
    # "https://openapi.tuyacn.com"  # China
}

# Device control examples
DEVICE_COMMANDS = {
    "light_on": [
        {
            "code": "switch_led",
            "value": True
        }
    ],
    "light_off": [
        {
            "code": "switch_led", 
            "value": False
        }
    ],
    "set_brightness": [
        {
            "code": "bright_value",
            "value": 50  # 0-100
        }
    ],
    "set_color": [
        {
            "code": "colour_data",
            "value": "{\"h\":0,\"s\":1000,\"v\":1000}"  # HSV format
        }
    ],
    "set_temperature": [
        {
            "code": "temp_value",
            "value": 25  # Temperature in Celsius
        }
    ]
}
