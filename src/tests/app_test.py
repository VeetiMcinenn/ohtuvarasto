"""Tests for the warehouse web interface."""

from src.app import create_app


def test_home_page_displays_empty_state():
    client = create_app().test_client()

    response = client.get("/")

    assert response.status_code == 200
    assert b"No warehouses yet" in response.data


def test_create_warehouse_and_add_and_remove_stock():
    client = create_app().test_client()

    response = client.post(
        "/warehouses",
        data={"name": "Main store", "capacity": "20"},
        follow_redirects=True,
    )
    assert response.status_code == 200
    assert b"Main store" in response.data
    assert b"20.00" in response.data

    response = client.post(
        "/warehouses/1/add", data={"amount": "12"}, follow_redirects=True
    )
    assert b"12.00" in response.data

    response = client.post(
        "/warehouses/1/take", data={"amount": "5"}, follow_redirects=True
    )
    assert b"7.00" in response.data
    assert b"13.00" in response.data


def test_invalid_warehouse_and_stock_values_are_rejected():
    client = create_app().test_client()

    response = client.post(
        "/warehouses", data={"name": "", "capacity": "-1"}, follow_redirects=True
    )
    assert b"Enter a name for the warehouse." in response.data
    assert b"No warehouses yet" in response.data

    client.post("/warehouses", data={"name": "Store", "capacity": "10"})
    response = client.post(
        "/warehouses/1/add", data={"amount": "nan"}, follow_redirects=True
    )
    assert b"Amount must be greater than zero." in response.data
    assert b"0.00" in response.data


def test_stock_operations_cannot_exceed_capacity_or_available_stock():
    client = create_app().test_client()
    client.post("/warehouses", data={"name": "Small", "capacity": "5"})

    response = client.post(
        "/warehouses/1/add", data={"amount": "8"}, follow_redirects=True
    )
    assert b"Only 5 units fit" in response.data
    assert b"5.00" in response.data

    response = client.post(
        "/warehouses/1/take", data={"amount": "9"}, follow_redirects=True
    )
    assert b"Only 5 units were available" in response.data
    assert b"0.00" in response.data


def test_unknown_warehouse_is_handled_gracefully():
    client = create_app().test_client()

    response = client.post(
        "/warehouses/99/add", data={"amount": "1"}, follow_redirects=True
    )

    assert response.status_code == 200
    assert b"Warehouse not found." in response.data
