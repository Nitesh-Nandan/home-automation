"""
Tuya Device Service

A service class that provides device-specific operations using the TuyaAPIClient.
"""

from typing import Dict, Any, List
from tuya_client import TuyaAPIClient


class TuyaDeviceService:
    """
    Service class for Tuya device operations
    
    This class provides high-level methods for device management operations
    using the generic TuyaAPIClient.
    """
    
    def __init__(self, client: TuyaAPIClient):
        """
        Initialize the device service
        
        Args:
            client: TuyaAPIClient instance
        """
        self.client = client
    
    def get_device_list(self, page_no: int = 1, page_size: int = 50) -> Dict[str, Any]:
        """
        Get list of devices
        
        Args:
            page_no: Page number
            page_size: Number of devices per page
            
        Returns:
            Device list data
        """
        return self.client.make_request(
            'GET', 
            '/v1.0/devices',
            params={'page_no': page_no, 'page_size': page_size}
        )
    
    def get_device_info(self, device_id: str) -> Dict[str, Any]:
        """
        Get device information
        
        Args:
            device_id: Device ID
            
        Returns:
            Device information
        """
        return self.client.make_request(
            'GET',
            f'/v1.0/devices/{device_id}'
        )
    
    def send_device_command(self, device_id: str, commands: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Send command to device
        
        Args:
            device_id: Device ID
            commands: List of commands to send
            
        Returns:
            Command execution result
        """
        return self.client.make_request(
            'POST',
            f'/v1.0/devices/{device_id}/commands',
            data={'commands': commands}
        )
    
    def get_device_status(self, device_id: str) -> Dict[str, Any]:
        """
        Get device status
        
        Args:
            device_id: Device ID
            
        Returns:
            Device status data
        """
        return self.client.make_request(
            'GET',
            f'/v1.0/devices/{device_id}/status'
        )
    
    def get_app_overview(self) -> Dict[str, Any]:
        """
        Get app device data overview
            
        Returns:
            App overview data
        """
        return self.client.make_request(
            'GET',
            '/v1.0/devices-survey'
        )
    
    def turn_on_device(self, device_id: str, switch_code: str = "switch_1") -> Dict[str, Any]:
        """
        Turn on a device
        
        Args:
            device_id: Device ID
            switch_code: Switch code (default: "switch_1")
            
        Returns:
            Command execution result
        """
        return self.send_device_command(device_id, [{"code": switch_code, "value": True}])
    
    def turn_off_device(self, device_id: str, switch_code: str = "switch_1") -> Dict[str, Any]:
        """
        Turn off a device
        
        Args:
            device_id: Device ID
            switch_code: Switch code (default: "switch_1")
            
        Returns:
            Command execution result
        """
        return self.send_device_command(device_id, [{"code": switch_code, "value": False}])
    
    def set_brightness(self, device_id: str, brightness: int, brightness_code: str = "bright_value") -> Dict[str, Any]:
        """
        Set device brightness
        
        Args:
            device_id: Device ID
            brightness: Brightness value (0-100)
            brightness_code: Brightness code (default: "bright_value")
            
        Returns:
            Command execution result
        """
        return self.send_device_command(device_id, [{"code": brightness_code, "value": brightness}])
    
    def set_color(self, device_id: str, color_data: str, color_code: str = "colour_data") -> Dict[str, Any]:
        """
        Set device color
        
        Args:
            device_id: Device ID
            color_data: Color data in JSON format (e.g., '{"h":0,"s":1000,"v":1000}')
            color_code: Color code (default: "colour_data")
            
        Returns:
            Command execution result
        """
        return self.send_device_command(device_id, [{"code": color_code, "value": color_data}])
