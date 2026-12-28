from app import app


def test_home():
    client = app.test_client()
    response = client.get("/")

    assert response.status_code == 200
    assert response.data == b"Hello! My Flask application is running."


def test_about():
    client = app.test_client()
    response = client.get("/about")

    assert response.status_code == 200
    assert response.data == b"This is my Docker Compose Flask application."


def test_health():
    client = app.test_client()
    response = client.get("/health")

    assert response.status_code == 200
    assert response.get_json() == {"status": "healthy"}
