import requests
from config import BASE_API_URL
import json


def test_get_users_filtered_by_id():
    params = {"id": 1}

    response = requests.get(f"{BASE_API_URL}/users", params=params)

    assert response.status_code == 200

    users = response.json()

    assert isinstance(users, list)
    assert len(users) == 1
    assert users[0]["id"] == 1

    print(type(response.json()))
    #print(response.json())
    print(json.dumps(response.json(), indent=4))