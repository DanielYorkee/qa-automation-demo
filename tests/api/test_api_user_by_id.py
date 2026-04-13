import requests
from config import BASE_API_URL

def test_get_user_by_id():
    response = requests.get(f"{BASE_API_URL}/users/1")

    assert response.status_code == 200

    user = response.json()

    assert user["id"] == 1
    assert "name" in user
    assert "email" in user