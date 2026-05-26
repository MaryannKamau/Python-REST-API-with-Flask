import pytest
from app import app, inventory
from unittest.mock import patch

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

# 1. TEST READ DIRECTORY
def test_get_all_inventory(client):
    response = client.get('/inventory')
    assert response.status_code == 200
    assert len(response.get_json()) >= 1

# 2. TEST POST VALIDATION 
def test_add_inventory_item(client):
    payload = {"product_name": "Test Apple Juice", "price": 1.99, "stock": 5}
    response = client.post('/inventory', json=payload)
    assert response.status_code == 201
    assert response.get_json()["product_name"] == "Test Apple Juice"

# 3. TEST PATCH OPERATION
def test_update_inventory_item(client):
    payload = {"price": 5.49}
    response = client.patch('/inventory/1', json=payload)
    assert response.status_code == 200
    assert response.get_json()["price"] == 5.49

# 4. TEST THE MOCKED EXTERNAL APIS INTERFACES
@patch('app.requests.get')
def test_search_external_product_mocked(mock_get, client):
    
    mock_get.return_value.status_code = 200
    mock_get.return_value.json.return_value = {
        "status": 1,
        "product": {
            "product_name": "Mocked Chocolate Bar",
            "brands": "Mock Cocoa Co",
            "ingredients_text": "Cocoa, milk, sugar"
        }
    }
    
    response = client.get('/external/search/111122223333')
    assert response.status_code == 200
    data = response.get_json()
    assert data["product_name"] == "Mocked Chocolate Bar"
