import pytest
from config import BASE_API_URL

@pytest.mark.parametrize(
    "case",
    [
        {"id": 1, "status": 200, "username": "Bret"},
        {"id": 2, "status": 200, "username": "Antonette"},
        {"id": 9999, "status": 404, "username": None},
    ],
    ids=["user_1", "user_2", "user_not_found"]
)
def test_users_complex(api_session, case):
    response = api_session.get(f"{BASE_API_URL}/users/{case['id']}")

    assert response.status_code == case["status"]

    if case["status"] == 200:
        user = response.json()
        assert user["username"] == case["username"]