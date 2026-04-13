import requests
from config import BASE_API_URL

def test_get_users():
    response = requests.get(f"{BASE_API_URL}/users")

    assert response.status_code == 200

    users = response.json()

    assert isinstance(users, list)
    assert len(users) > 0