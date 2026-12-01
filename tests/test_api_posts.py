import requests

BASE_URL = "https://jsonplaceholder.typicode.com"


def test_get_post_has_expected_fields():
    response = requests.get(f"{BASE_URL}/posts/1", timeout=10)
    assert response.status_code == 200
    body = response.json()
    assert body["id"] == 1
    assert set(body) == {"userId", "id", "title", "body"}


def test_filter_posts_by_user():
    response = requests.get(f"{BASE_URL}/posts", params={"userId": 1}, timeout=10)
    assert response.status_code == 200
    posts = response.json()
    assert len(posts) == 10
    assert all(post["userId"] == 1 for post in posts)


def test_create_post_returns_201_and_echoes_data():
    payload = {"title": "qa sample", "body": "created from pytest", "userId": 1}
    response = requests.post(f"{BASE_URL}/posts", json=payload, timeout=10)
    assert response.status_code == 201
    body = response.json()
    assert body["title"] == payload["title"]
    assert "id" in body


def test_missing_post_returns_404():
    response = requests.get(f"{BASE_URL}/posts/99999", timeout=10)
    assert response.status_code == 404
