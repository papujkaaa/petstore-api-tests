import pytest
import requests
import random

@pytest.mark.parametrize("pet_id", ["abc", "1.5"])
def test_get_pet_invalid_id_returns_400(base_url, pet_id):
    assert requests.get(f"{base_url}/pet/{pet_id}",
                        timeout=5).status_code == 400

@pytest.mark.parametrize("pet_id", [0, 9999999999999])
def test_get_pet_nonexisting_returns_404(base_url, pet_id):
    assert requests.get(f"{base_url}/pet/{pet_id}",
                        timeout=5).status_code == 404

def test_find_by_status_missing_params_returns_400(base_url):
    assert requests.get(f"{base_url}/pet/findByStatus/",
                        timeout=5).status_code == 400

@pytest.mark.parametrize("status", ["garbage", "AVAILABLE"])
def test_find_by_status_invalid_value_returns_400(status, base_url):
    assert requests.get(f"{base_url}/pet/findByStatus/",
                        params={"status": status},
                        timeout=5).status_code == 400

@pytest.mark.xfail(reason="BUG-1: сервер отдаёт 200 вместо 400/422 по спеке")
@pytest.mark.parametrize("missing_field", ["name", "photoUrls"])
def test_post_missing_required_fields(base_url, missing_field):
    pet_id = random.randint(10**8, 10**9)
    request_body = {
        "id": pet_id,
        "name": "koshak",
        "photoUrls": ["url"],
        "status": "available",
    }
    request_body.pop(missing_field)
    post_resp = None

    try:
        post_resp = requests.post(f"{base_url}/pet/",
                                  json=request_body,
                                  timeout=5)
        assert post_resp.status_code in (400, 422)
    finally:
        if post_resp is not None and post_resp.status_code == 200:
            assert requests.delete(f"{base_url}/pet/{pet_id}",
                                   timeout=5).status_code == 200

@pytest.mark.xfail(reason="BUG-2: сервер отдаёт 200 вместо 400/422 по спеке")
def test_post_status_outside_enum(base_url):
    pet_id = random.randint(10**8, 10**9)
    post_resp = None
    try:
        post_resp = requests.post(f"{base_url}/pet/",
                                  json={"id": pet_id,
                                        "name": "koshak",
                                        "photoUrls": ["url"],
                                        "status": "zombie"},
                                  timeout=5)
        assert post_resp.status_code in (400, 422)
    finally:
        if post_resp is not None and post_resp.status_code == 200:
            assert requests.delete(f"{base_url}/pet/{pet_id}",
                                   timeout=5).status_code == 200

@pytest.mark.xfail(reason="BUG-3: сервер отдаёт 500 вместо 200 по спеке")
def test_post_without_id_is_valid(base_url):
    request_body = {
        "name": "koshak",
        "photoUrls": ["url"],
        "status": "available",
    }
    pet_id = None

    try:
        resp = requests.post(f"{base_url}/pet/",
                         json=request_body,
                         timeout=5)
        assert resp.status_code == 200

        pet_id = resp.json()["id"]
    finally:
        if pet_id is not None:
            delete_resp = requests.delete(f"{base_url}/pet/{pet_id}",
                                          timeout=5)
            assert delete_resp.status_code == 200

def test_delete_nonexisting_returns_200(base_url):
    assert requests.get(f"{base_url}/pet/{9999999999999}/",
                        timeout=5).status_code == 404
    assert requests.delete(f"{base_url}/pet/{9999999999999}/",
                           timeout=5).status_code == 200