from fastapi.testclient import TestClient
from src.main import app


client = TestClient(app)


def test_api_route_valid():

    response = client.post('/validate', json={'password':'AbTp9fok@'})

    assert response.status_code == 200
    assert response.json() is True


def test_api_route_invalid():

    response = client.post('/validate', json={'password':'AbTp9fok'})

    assert response.status_code == 200
    assert response.json() is False


def test_api_route_not_found():

    response = client.post('/', json={'password':'AbTp9fok@'})

    assert response.status_code == 404
    assert response.json() == {"detail": "Not Found"}


def test_api_payload_invalid():

    response = client.post('/validate', json={'pass':'AbTp9fok@'})

    assert response.status_code == 422
    assert response.json() == {
    "detail": [
        {
            "type": "missing",
            "loc": [
                "body",
                "password"
            ],
            "msg": "Field required",
            "input": {
                "pass": "AbTp9fok@"
            }
        }
    ]
}
