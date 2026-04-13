import pytest
from config import BASE_API_URL


@pytest.mark.parametrize("user_id", [1, 2, 3])
def test_users_by_id(api_session, user_id):
    print(f"\nConsultando user_id = {user_id}")

    response = api_session.get(f"{BASE_API_URL}/users/{user_id}")

    assert response.status_code == 200

    user = response.json()

    print(f"El usuario devuelto tiene id = {user['id']}")

    assert user["id"] == user_id