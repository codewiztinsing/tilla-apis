import requests
import json
from typing import Dict, Any, Optional


def register_user(role: int, username: str, email: str, password: str) -> Dict[str, Any]:
    url = "http://localhost:8000/api/v1/register/"
    headers = {
        "Content-Type": "application/json"
    }
    data = {
        "role": role,
        "username": username,
        "email": email,
        "password": password
    }

    resp = requests.post(url, headers=headers, data=json.dumps(data))
    return resp.json()


if __name__ == "__main__":
    register_user(1,"testuser", "testuser@example.com", "testpassword")