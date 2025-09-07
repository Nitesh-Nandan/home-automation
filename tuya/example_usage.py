"""
Example usage of Tuya API client
"""

from tuya_client import TuyaAPIClient
from device_service import TuyaDeviceService
from config import TUYA_CONFIG, DEVICE_COMMANDS
import json


def main():
    """Example usage of the Tuya API client"""
    
    # Initialize the client and device service
    client = TuyaAPIClient(
        client_id=TUYA_CONFIG["client_id"],
        client_secret=TUYA_CONFIG["client_secret"],
        base_url=TUYA_CONFIG["base_url"]
    )
    device_service = TuyaDeviceService(client)
    
    device_id = TUYA_CONFIG["device_id"]
    
    try:
        print("=== Tuya API Client Example ===\n")
        
        # 1. Get app overview
        print("1. Getting app overview...")
        overview = device_service.get_app_overview()
        print(f"App Overview: {json.dumps(overview, indent=2)}\n")
        
        # 2. Get device list
        print("2. Getting device list...")
        devices = device_service.get_device_list(page_no=1, page_size=10)
        print(f"Devices: {json.dumps(devices, indent=2)}\n")
        
        # 3. Work with specific device
        print(f"3. Working with device: {device_id}")
        
        # Get device information
        print("\n   a) Getting device information...")
        device_info = device_service.get_device_info(device_id)
        print(f"   Device Info: {json.dumps(device_info, indent=2)}")
        
        # Get device status
        print("\n   b) Getting device status...")
        device_status = device_service.get_device_status(device_id)
        print(f"   Device Status: {json.dumps(device_status, indent=2)}")
        
        # Example device control (uncomment to test)
        # print("\n   c) Sending device command...")
        # command_result = device_service.send_device_command(
        #     device_id, 
        #     DEVICE_COMMANDS["light_on"]
        # )
        # print(f"   Command Result: {json.dumps(command_result, indent=2)}")
            
    except Exception as e:
        print(f"Error: {e}")
        print("\nMake sure to:")
        print("1. Update your credentials in config.py")
        print("2. Check your internet connection")
        print("3. Verify your Tuya project settings")


def control_device_example(device_id: str, command_type: str):
    """
    Example function to control a specific device
    
    Args:
        device_id: The device ID to control
        command_type: Type of command (light_on, light_off, set_brightness, etc.)
    """
    client = TuyaAPIClient(
        client_id=TUYA_CONFIG["client_id"],
        client_secret=TUYA_CONFIG["client_secret"],
        base_url=TUYA_CONFIG["base_url"]
    )
    device_service = TuyaDeviceService(client)
    
    if command_type not in DEVICE_COMMANDS:
        print(f"Unknown command type: {command_type}")
        print(f"Available commands: {list(DEVICE_COMMANDS.keys())}")
        return
    
    try:
        print(f"Sending {command_type} command to device {device_id}...")
        result = device_service.send_device_command(
            device_id, 
            DEVICE_COMMANDS[command_type]
        )
        print(f"Command result: {json.dumps(result, indent=2)}")
        
    except Exception as e:
        print(f"Error controlling device: {e}")


if __name__ == "__main__":
    main()
    
    # Example of controlling a specific device
    # control_device_example("your_device_id_here", "light_on")
