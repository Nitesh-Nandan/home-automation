import json
from tuya_client import TuyaAPIClient
from device_service import TuyaDeviceService
from config import TUYA_CONFIG


# Example usage
if __name__ == "__main__":
    # Configuration from environment variables
    CLIENT_ID = TUYA_CONFIG["client_id"]
    CLIENT_SECRET = TUYA_CONFIG["client_secret"]
    DEVICE_ID = TUYA_CONFIG["device_id"]
    BASE_URL = TUYA_CONFIG["base_url"]
    
    # Initialize client and device service
    client = TuyaAPIClient(CLIENT_ID, CLIENT_SECRET, BASE_URL)
    device_service = TuyaDeviceService(client)
    
    try:
        # Get device info
        print(f"Getting device info for {DEVICE_ID}...")
        device_info = device_service.get_device_info(DEVICE_ID)
        print(f"Device Info: {json.dumps(device_info, indent=2)}")
        
        # Get device status
        print(f"\nGetting device status for {DEVICE_ID}...")
        device_status = device_service.get_device_status(DEVICE_ID)
        print(f"Device Status: {json.dumps(device_status, indent=2)}")
        
        # Send command to device
        print(f"\nSending command to {DEVICE_ID}...")
        commands = [{"code": "switch_1", "value": True}]
        command_result = device_service.send_device_command(DEVICE_ID, commands)
        print(f"Command Result: {json.dumps(command_result, indent=2)}")
            
    except Exception as e:
        print(f"Error: {e}")
