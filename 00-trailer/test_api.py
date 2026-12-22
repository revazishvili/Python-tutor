import pytest
from fastapi.testclient import TestClient

from api import app, devices

client = TestClient(app)
ROUTER = {"name": "router-1", "address": "192.0.2.1"}


@pytest.fixture(autouse=True)
def empty_inventory():
    devices.clear()


def test_add_device():
    reply = client.post("/devices", json=ROUTER)
    assert reply.status_code == 201


def test_find_device():
    client.post("/devices", json=ROUTER)
    reply = client.get("/devices/router-1")
    assert reply.json()["address"] == "192.0.2.1"


def test_no_duplicates():
    client.post("/devices", json=ROUTER)
    reply = client.post("/devices", json=ROUTER)
    assert reply.status_code == 409


def test_unknown_device():
    assert client.get("/devices/ghost").status_code == 404


def test_health_counts_online():
    client.post("/devices", json=ROUTER)
    assert client.get("/health").json()["online"] == 1
