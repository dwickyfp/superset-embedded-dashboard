import requests
import json

# Replace with your Superset instance URL
SUPERSET_URL = 'http://localhost:8088'
USERNAME = 'admin'
PASSWORD = 'admin'
dashboard_id = 'b3711e89-dfba-4d77-99a9-4bfd767389b1' 

def get_access_token():
    """
    Authenticate with Superset and retrieve an access token.
    """
    login_url = f'{SUPERSET_URL}/api/v1/security/login'
    
    payload = {
        'username': USERNAME,
        'password': PASSWORD,
        'provider': 'db'
    }
    
    headers = {
        'Content-Type': 'application/json'
    }
    
    try:
        response = requests.post(login_url, json=payload, headers=headers)
        
        if response.status_code == 200:
            data = response.json()
            access_token = data.get('access_token')
            if access_token:
                print(f'Successfully obtained access token')
                return access_token
            else:
                print('Error: Access token not found in response.')
                return None
        else:
            print(f'Authentication failed. Status Code: {response.status_code}')
            print(f'Response: {response.text}')
            return None
    except requests.exceptions.RequestException as e:
        print(f'Request error: {e}')
        return None

def get_guest_token(access_token, dashboard_id):
    """
    Generate a guest token for embedding a specific dashboard.
    """
    guest_token_url = f'{SUPERSET_URL}/api/v1/security/guest_token'
    
    payload = {
        "user": {
            "username": "embedded.user",
            "first_name": "Embedded",
            "last_name": "User"
        },
        "resources": [
            {
                "type": "dashboard",
                "id": dashboard_id
            }
        ],
        "rls": []
    }
    
    headers = {
        'Content-Type': 'application/json',
        'Authorization': f'Bearer {access_token}'
    }
    
    try:
        response = requests.post(guest_token_url, json=payload, headers=headers)
        
        if response.status_code == 200:
            data = response.json()
            guest_token = data.get('token')
            if guest_token:
                print(f'Successfully obtained guest token')
                return guest_token
            else:
                print('Error: Guest token not found in response.')
                return None
        else:
            print(f'Guest token generation failed. Status Code: {response.status_code}')
            print(f'Response: {response.text}')
            return None
    except requests.exceptions.RequestException as e:
        print(f'Request error: {e}')
        return None

if __name__ == '__main__':
    access_token = get_access_token()
    if access_token:
        guest_token = get_guest_token(access_token, dashboard_id)
        if guest_token:
            print(f"Guest Token : {guest_token}")
        print('Token saved to access_token.txt')