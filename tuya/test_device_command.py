import hashlib
import hmac
import time
import uuid
import requests
import json

def test_device_command():
    """Test device command with hardcoded access token"""
    
    # Your credentials
    client_id = "ndcurgc5tqvkrj38wu79"
    client_secret = "8062ace422bd49b6b5b122050f677338"
    device_id = "d7be7a91805f839dbeejai"
    
    # Use the access token from the working API call
    access_token = "54c623e981bb9ed44118b736ba1e16ed"
    
    # API endpoint
    method = "POST"
    url = f"/v1.0/devices/{device_id}/commands"
    body = json.dumps({"commands": [{"code": "switch_1", "value": True}]})
    
    # Generate timestamp and nonce
    timestamp = str(int(time.time() * 1000))
    nonce = str(uuid.uuid4()).replace('-', '')
    
    # Calculate Content-SHA256
    content_sha256 = hashlib.sha256(body.encode('utf-8')).hexdigest()
    
    # Build stringToSign
    string_to_sign = f"{method}\n{content_sha256}\n\n{url}"
    
    # Build the string for HMAC (general business API)
    str_to_hash = f"{client_id}{access_token}{timestamp}{nonce}{string_to_sign}"
    
    # Generate HMAC-SHA256 signature
    signature = hmac.new(
        client_secret.encode('utf-8'),
        str_to_hash.encode('utf-8'),
        hashlib.sha256
    ).hexdigest().upper()
    
    print("=== Testing Device Command ===")
    print(f"Method: {method}")
    print(f"URL: {url}")
    print(f"Body: {body}")
    print(f"Content-SHA256: {content_sha256}")
    print(f"String to Sign: {repr(string_to_sign)}")
    print(f"Generated Signature: {signature}")
    print()
    
    # Make the request
    headers = {
        'Content-Type': 'application/json',
        'client_id': client_id,
        'access_token': access_token,
        'sign_method': 'HMAC-SHA256',
        'sign': signature,
        't': timestamp,
        'nonce': nonce
    }
    
    full_url = f"https://openapi.tuyain.com{url}"
    
    print("Making request...")
    print(f"URL: {full_url}")
    print(f"Headers: {json.dumps(headers, indent=2)}")
    print(f"Body: {body}")
    
    try:
        response = requests.post(full_url, headers=headers, data=body)
        print(f"\nResponse Status: {response.status_code}")
        print(f"Response: {response.text}")
        
        if response.status_code == 200:
            result = response.json()
            if result.get('success'):
                print("✅ SUCCESS! Device command worked!")
            else:
                print(f"❌ API Error: {result.get('msg', 'Unknown error')}")
        else:
            print(f"❌ HTTP Error: {response.status_code}")
            
    except Exception as e:
        print(f"❌ Request Error: {e}")

if __name__ == "__main__":
    test_device_command()
