import requests
import json
from config import BASE_API_URL

def test_inspect_user_json():
    response = requests.get(f"{BASE_API_URL}/users/1")

    assert response.status_code == 200

    user = response.json()

    assert isinstance(user, dict)

    assert "id" in user
    assert "name" in user
    assert "username" in user
    assert "email" in user
    assert "address" in user
    assert "phone" in user
    assert "website" in user
    assert "company" in user
    assert "name" in user
    assert "lat" in user["address"]["geo"]
    assert "lng" in user["address"]["geo"]
    assert "geo" in user["address"] 

    assert user["id"] == 1
    assert user["name"] == "Leanne Graham"
    assert user["username"] == "Bret"
    assert user["email"] == "Sincere@april.biz"
    assert user["address"]["geo"]["lat"] == "-37.3159"


    assert isinstance(user["id"], int)
    assert isinstance(user["name"], str)
    assert isinstance(user["username"], str)
    assert isinstance(user["email"], str)
    assert isinstance(user["address"], dict)
    assert isinstance(user["company"], dict)

    print(f"Tipo de user: {type(user)}")
    print(f"Keys del user: {user.keys()}")
    print(f"Tipo de 'name': {type(user["name"])}")
    
    print(f"tipo address: {type(user["address"])}")
    print(f"claves address: {user["address"].keys()}")
    print(f"\naddress completo:\n{json.dumps(user["address"], indent=4)}")
    print(f"tipo geo {type(user["address"]["geo"])}")
    print(f"claves geo: {user["address"]["geo"].keys()}")
    print(f"\ngeo completo:\n{json.dumps(user["address"]["geo"], indent=4)}")


    geo = user.get("address", {}).get("geo", {})
    print(f"geo: {geo}")
    print(f"tipo de company: {type(user["company"])}")
    print(f"claves company: {user["company"].keys()}")
    print(f"\nCompany completo:\n{json.dumps(user['company'], indent=4)}")

    assert True

    print(json.dumps(user, indent=4))