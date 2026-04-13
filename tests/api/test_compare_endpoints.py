import requests
from config import BASE_API_URL


def test_compare_endpoints():
    res_list = requests.get(f"{BASE_API_URL}/users?id=1")
    res_single = requests.get(f"{BASE_API_URL}/users/1")

    users = res_list.json()
    user = res_single.json()

    print("Tipo users:", type(users))
    print("Tipo user:", type(user))

    assert isinstance(users, list)
    assert isinstance(user, dict)