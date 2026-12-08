from jwt_api import app
from fastapi.testclient import TestClient

client = TestClient(app)


def test_get_product():
  response = client.get("/products/-10")
  assert response.status_code == 400
  assert response.json().get("product_id") == -10


  