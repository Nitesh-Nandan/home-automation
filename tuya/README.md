# Tuya IoT Platform API Client

A modular Python client for interacting with the Tuya IoT Platform API using HMAC-SHA256 signature authentication.

## Architecture

The codebase is organized into separate, focused modules:

- **`tuya_client.py`** - Generic API client that handles authentication and provides a clean interface for making API calls
- **`device_service.py`** - Device-specific service class that provides high-level device operations
- **`config.py`** - Configuration file for credentials and device commands
- **`main.py`** - Example usage and testing
- **`example_usage.py`** - Comprehensive examples

## Features

- ✅ HMAC-SHA256 signature authentication
- ✅ Automatic token management and refresh
- ✅ Modular architecture with separation of concerns
- ✅ Device listing and information retrieval
- ✅ Device control and command sending
- ✅ App overview and analytics data
- ✅ Support for multiple data centers
- ✅ Clean, generic API client interface

## Setup

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Get Tuya API Credentials

1. Go to [Tuya IoT Platform](https://iot.tuya.com/)
2. Create a project or use an existing one
3. Get your:
   - **Access ID** (client_id)
   - **Access Secret** (client_secret)
   - **Schema** (app identifier)

### 3. Configure Credentials

Edit `config.py` and update your credentials:

```python
TUYA_CONFIG = {
    "client_id": "your_actual_client_id",
    "client_secret": "your_actual_client_secret", 
    "schema": "your_actual_schema",
    "base_url": "https://openapi.tuyain.com",  # India data center
}
```

## Usage

### Basic Usage

```python
from tuya_client import TuyaAPIClient
from device_service import TuyaDeviceService
from config import TUYA_CONFIG

# Initialize client and device service
client = TuyaAPIClient(
    client_id=TUYA_CONFIG["client_id"],
    client_secret=TUYA_CONFIG["client_secret"]
)
device_service = TuyaDeviceService(client)

# Get app overview
overview = device_service.get_app_overview()
print(overview)

# Get device list
devices = device_service.get_device_list()
print(devices)
```

### Device Control

```python
# Get device status
device_status = device_service.get_device_status(device_id)

# Send command to device
commands = [
    {
        "code": "switch_led",
        "value": True
    }
]
result = device_service.send_device_command(device_id, commands)

# Or use convenience methods
device_service.turn_on_device(device_id)
device_service.turn_off_device(device_id)
device_service.set_brightness(device_id, 50)
```

### Generic API Calls

```python
# Use the generic client for any API endpoint
response = client.make_request('GET', '/v1.0/devices/device_id')
response = client.make_request('POST', '/v1.0/devices/device_id/commands', data={'commands': [...]})
```

### Run Example

```bash
python example_usage.py
```

## API Methods

### TuyaAPIClient (Generic API Client)
- `make_request(method, endpoint, params, data, headers)` - Make authenticated API request
- `_get_access_token()` - Get or refresh access token (internal)
- `_generate_signature()` - Generate HMAC-SHA256 signature (internal)

### TuyaDeviceService (Device Operations)
- `get_device_list(page_no, page_size)` - Get list of devices
- `get_device_info(device_id)` - Get device information
- `get_device_status(device_id)` - Get device status
- `send_device_command(device_id, commands)` - Send commands to device
- `turn_on_device(device_id, switch_code)` - Turn on device
- `turn_off_device(device_id, switch_code)` - Turn off device
- `set_brightness(device_id, brightness, brightness_code)` - Set device brightness
- `set_color(device_id, color_data, color_code)` - Set device color
- `get_app_overview()` - Get app device data overview

## Data Centers

The client supports multiple Tuya data centers:

- **India**: `https://openapi.tuyain.com`
- **Europe**: `https://openapi.tuyaeu.com`
- **America**: `https://openapi.tuyaus.com`
- **China**: `https://openapi.tuyacn.com`

## Common Device Commands

The `config.py` file includes common device commands:

```python
DEVICE_COMMANDS = {
    "light_on": [{"code": "switch_led", "value": True}],
    "light_off": [{"code": "switch_led", "value": False}],
    "set_brightness": [{"code": "bright_value", "value": 50}],
    "set_color": [{"code": "colour_data", "value": "{\"h\":0,\"s\":1000,\"v\":1000}"}],
    "set_temperature": [{"code": "temp_value", "value": 25}]
}
```

## Error Handling

The client includes comprehensive error handling:

- Automatic token refresh
- HTTP error handling
- API response validation
- Detailed error messages

## Security

- Uses HMAC-SHA256 for request signing
- Automatic token management
- Secure credential handling
- Request timestamp validation

## Documentation

For more details, refer to the [Tuya IoT Platform API Documentation](https://developer.tuya.com/en/docs/iot/new-singnature?id=Kbw0q34cs2e5g).
