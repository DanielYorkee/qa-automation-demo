import requests
import json
from config import BASE_API_URL


def test_inspect_users_json():
    response = requests.get(f"{BASE_API_URL}/users")

    assert response.status_code == 200

    users = response.json()

    print(type(users))
    print(type(users[0]))
    print(users[0].keys())

    for user in users:
        assert "id" in user
        assert "name" in user
        assert "email" in user
    
    assert True

    print(json.dumps(users, indent=4))