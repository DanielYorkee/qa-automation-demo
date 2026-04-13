import requests
import json
from config import BASE_API_URL


def test_create_post():
    payload = {
        "title": "Mi post de prueba",
        "body": "Contenido de prueba desde pytest",
        "userId": 1
    }

    response = requests.post(
        f"{BASE_API_URL}/posts",
        json=payload
    )

    assert response.status_code == 201
    assert "application/json" in response.headers["Content-Type"]

    response_body = response.json()

    print("titulo:", response_body["title"])
    print("body:", response_body["body"])
    print(json.dumps(response_body, indent=4))

    assert response_body["title"] == payload["title"]
    assert response_body["body"] == payload["body"]
    assert response_body["userId"] == payload["userId"]
    assert "id" in response_body

    assert isinstance(response_body["title"], str)
    assert isinstance(response_body["body"], str)
    assert isinstance(response_body["userId"], int)
    assert isinstance(response_body["id"], int)