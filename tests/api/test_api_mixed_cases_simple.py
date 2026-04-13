import pytest
from config import BASE_API_URL


@pytest.mark.parametrize(
    "user_id, expected_status",
    [
        (1, 200),
        (2, 200),
        (3, 200),
        (9999, 404),  # caso negativo
    ],
    ids=[
        "user_1_ok",
        "user_2_ok",
        "user_3_ok",
        "user_not_found",
    ]
)
def test_users_mixed_cases(api_session, user_id, expected_status):
    print("\n==============================")
    print(f"Probando user_id = {user_id}")
    print("==============================")

    response = api_session.get(f"{BASE_API_URL}/users/{user_id}")

    print(f"Status recibido: {response.status_code}")

    assert response.status_code == expected_status

    # Solo validar body si es 200
    if expected_status == 200:
        user = response.json()

        print(f"Username: {user['username']}")

        assert user["id"] == user_id