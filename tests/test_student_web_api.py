import pytest
import requests
from app import db

@pytest.fixture
def base_url():
    return "http://127.0.0.1:5000/students"


def test_get_students(base_url):
    res = requests.get(base_url)

    assert res.status_code == 200
    assert res.reason == "OK"
    assert isinstance(res.json(), list)

def test_add_student(base_url):
    student = {
        "name": "John Doe",
        "age": 20
    }

    res = requests.post(base_url, json=student)

    assert res.status_code in [200, 201]

    data = res.json()
    assert data["name"] == "John Doe"
    assert data["age"] == 20
    assert "id" in data

def test_get_student_by_id(base_url):
     # Arrange
     student = {"name": "Jane Doe", "age": 22}
     create_res = requests.post(base_url, json=student)
     student_id = create_res.json()["id"]

     # Act
     res = requests.get(f"{base_url}/{student_id}")

     # Assert
     assert  res.status_code == 200

     data = res.json()
     assert data["id"] == student_id
     assert data["name"] == "Jane Doe"
     assert data["age"] == 22

def test_update_student(base_url):
    # Arrange - create student first
    student = {
        "name": "Before Update",
        "age": 30
    }

    create_res = requests.post(base_url, json=student)
    student_id = create_res.json()["id"]

    updated_student = {
        "id": student_id,
        "name": "After Update",
        "age": 31
    }

    # Act
    res = requests.put(base_url, json=updated_student)

    # Assert
    assert res.status_code == 200

    data = res.json()
    assert data["id"] == student_id
    assert data["name"] == "After Update"
    assert data["age"] == 31


def test_delete_student(base_url):
    # Arrange - create student first
    student = {
        "name": "Delete Me",
        "age": 40
    }

    create_res = requests.post(base_url, json=student)
    student_id = create_res.json()["id"]

    # Act
    delete_res = requests.delete(f"{base_url}/{student_id}")

    # Assert
    assert delete_res.status_code == 200

    # Verify deleted
    get_res = requests.get(f"{base_url}/{student_id}")
    assert get_res.status_code == 404

def test_add_student_invalid_age(base_url):
    student = {
        "name": "Too Young",
        "age": 17
    }

    res = requests.post(base_url, json=student)

    assert res.status_code == 400