"""Tests for main application."""

import pytest
from fastapi.testclient import TestClient
from app.main import app


client = TestClient(app)


def test_read_root():
    """Test root endpoint."""
    response = client.get("/api/v1/")
    assert response.status_code == 200
    data = response.json()
    assert "message" in data
    assert "version" in data


def test_health_check():
    """Test health check endpoint."""
    response = client.get("/api/v1/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"
    assert "app_name" in data
    assert "version" in data


def test_create_item():
    """Test creating an item."""
    item_data = {
        "name": "Test Item",
        "description": "Test Description",
        "price": 99.99,
        "tax": 9.99
    }
    response = client.post("/api/v1/items/", json=item_data)
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == item_data["name"]
    assert data["price"] == item_data["price"]
    assert "id" in data


def test_read_items():
    """Test reading items list."""
    response = client.get("/api/v1/items/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_read_item():
    """Test reading a specific item."""
    # First create an item
    item_data = {
        "name": "Test Item",
        "description": "Test Description",
        "price": 99.99
    }
    create_response = client.post("/api/v1/items/", json=item_data)
    item_id = create_response.json()["id"]
    
    # Then read it
    response = client.get(f"/api/v1/items/{item_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == item_id
    assert data["name"] == item_data["name"]


def test_update_item():
    """Test updating an item."""
    # First create an item
    item_data = {
        "name": "Test Item",
        "description": "Test Description",
        "price": 99.99
    }
    create_response = client.post("/api/v1/items/", json=item_data)
    item_id = create_response.json()["id"]
    
    # Then update it
    updated_data = {
        "name": "Updated Item",
        "description": "Updated Description",
        "price": 149.99
    }
    response = client.put(f"/api/v1/items/{item_id}", json=updated_data)
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == updated_data["name"]
    assert data["price"] == updated_data["price"]


def test_delete_item():
    """Test deleting an item."""
    # First create an item
    item_data = {
        "name": "Test Item",
        "description": "Test Description",
        "price": 99.99
    }
    create_response = client.post("/api/v1/items/", json=item_data)
    item_id = create_response.json()["id"]
    
    # Then delete it
    response = client.delete(f"/api/v1/items/{item_id}")
    assert response.status_code == 200
    
    # Verify it's deleted
    get_response = client.get(f"/api/v1/items/{item_id}")
    assert get_response.status_code == 404


def test_read_nonexistent_item():
    """Test reading a non-existent item."""
    response = client.get("/api/v1/items/999999")
    assert response.status_code == 404
