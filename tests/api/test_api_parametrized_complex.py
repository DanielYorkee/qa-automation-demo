import pytest
from config import BASE_API_URL


test_cases = [
    {
        "user_id": 1,
        "expected_name": "Leanne Graham",
        "expected_username": "Bret",
        "expected_email": "Sincere@april.biz",
    },
    {
        "user_id": 2,
        "expected_name": "Ervin Howell",
        "expected_username": "Antonette",
        "expected_email": "Shanna@melissa.tv",
    },
    {
        "user_id": 3,
        "expected_name": "Clementine Bauch",
        "expected_username": "Samantha",
        "expected_email": "Nathan@yesenia.net",
    },
]


@pytest.mark.parametrize("case_data", test_cases)
def test_users_with_complex_data(api_session, case_data):
    print("\n====================================")
    print(f"Ejecutando caso para user_id = {case_data['user_id']}")
    print("====================================")
   

    response = api_session.get(f"{BASE_API_URL}/users/{case_data['user_id']}")

    assert response.status_code == 200

    user = response.json()

    assert user["id"] == case_data["user_id"]
    assert user["name"] == case_data["expected_name"]
    assert user["username"] == case_data["expected_username"]
    assert user["email"] == case_data["expected_email"]

    print(f"userid: {user["username"]}")
   