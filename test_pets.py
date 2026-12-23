import pytest
import random
import requests

@pytest.mark.parametrize("status", ["available", "sold", "pending"])
def test_find_by_status(base_url, status):
    resp = requests.get(f"{base_url}/pet/findByStatus",
                        params={"status": status},
                        timeout=5)
    assert resp.status_code == 200
    pets = resp.json()
    assert len(pets) > 0
    assert all(pet["status"] == status for pet in pets)
    assert isinstance(pets, list)

def test_create_pet_with_valid_data(base_url):
    random_id = random.randint(10**8, 10**9)
    create_resp = requests.post(f"{base_url}/pet",
                                 json = {"id": random_id,
                                         "name": "patrick",
                                         "photoUrls": ["url"],
                                         "status": "available"},
                                 timeout=5)
    assert create_resp.status_code == 200
    pet = create_resp.json()
    assert (pet["id"], pet["name"], pet["status"], pet["photoUrls"]) == (random_id, "patrick", "available", ["url"])
    delete_resp = requests.delete(f"{base_url}/pet/{random_id}", timeout=5)
    assert delete_resp.status_code == 200
    get_resp = requests.get(f"{base_url}/pet/{random_id}", timeout=5)
    assert get_resp.status_code == 404

def test_get_pet_by_id(base_url):
    random_id = random.randint(10**8, 10**9)
    create_resp = requests.post(f"{base_url}/pet",
                                json = {"id": random_id,
                                        "name": "koshak",
                                        "photoUrls": ["url"],
                                        "status": "available"},
                                timeout=5)
    assert create_resp.status_code == 200
    get_resp = requests.get(f"{base_url}/pet/{random_id}", timeout=5)
    assert get_resp.status_code == 200
    pet = get_resp.json()
    assert (pet["id"], pet["name"], pet["status"], pet["photoUrls"]) == (random_id, "koshak", "available", ["url"])
    delete_resp = requests.delete(f"{base_url}/pet/{random_id}", timeout=5)
    assert delete_resp.status_code == 200
    assert requests.get(f"{base_url}/pet/{random_id}", timeout=5).status_code == 404

def test_get_existing_pet_from_list(base_url):
    get_resp = requests.get(f"{base_url}/pet/findByStatus",
                            params={"status": "available"},
                            timeout=5)
    assert get_resp.status_code == 200
    pets = get_resp.json()
    assert pets
    listed_pet = pets[0]
    pet_id = listed_pet["id"]
    pet_resp = requests.get(f"{base_url}/pet/{pet_id}", timeout=5)
    assert pet_resp.status_code == 200
    pet = pet_resp.json()
    assert ((pet["id"], pet["name"], pet["photoUrls"], pet["status"]) ==
            (pet_id, listed_pet["name"], listed_pet["photoUrls"], listed_pet["status"]))

def test_delete_pet_removes_it(base_url):
    random_id = random.randint(10**8, 10**9)
    create_resp = requests.post(f"{base_url}/pet",
                                json={"id": random_id,
                                      "name": "sobak",
                                      "photoUrls": ["url"],
                                      "status": "available"},
                                timeout=5)
    assert create_resp.status_code == 200
    delete_resp = requests.delete(f"{base_url}/pet/{random_id}", timeout=5)
    assert delete_resp.status_code == 200
    assert requests.get(f"{base_url}/pet/{random_id}", timeout=5).status_code == 404
