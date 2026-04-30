from sys import exc_info

import pytest
from unittest.mock import patch, Mock
import app.service as service
import app.db
from app.service import ServiceError


# ─── get_student_by_id ───────────────────────────────────────

@patch("app.service.db.get_student")
def test_get_student_positive(mock_get_student: Mock):
    # Arrange
    mock_get_student.return_value = {"id": 1, "name": "John Doe", "age": 20}
    # Act
    result = service.get_student(1)
    # Assert
    assert result == {"id": 1, "name": "John Doe", "age": 20}
    # Validation
    mock_get_student.assert_called_with(1)


# ─── get_students ──────────ֿֿֿֿֿֿ───────────────
@patch("app.service.db.get_students")
def test_get_students(mock_get_students: Mock):
    # Arrange
    mock_get_students.return_value = [
        {"id": 1, "name": "John Doe", "age": 20},
        {"id": 2, "name": "Jane Smith", "age": 22}
    ]
    # Act
    result = service.get_students()
    # Assert
    assert  result == [
        {"id": 1, "name": "John Doe", "age": 20},
        {"id": 2, "name": "Jane Smith", "age": 22}
    ]
    # Validation
    mock_get_students.assert_called_once()


# ─── add_student ───────────────────────────────────────
@patch("app.service.db.add_student")
def test_add_student_positive(mock_add_student: Mock):
    # Arrange
    new_student = {"name": "Amir", "age": 40}
    added_student = {"id": 3, "name": "Amir", "age": 40}
    mock_add_student.return_value = added_student

    # Act
    result = service.add_student(new_student)

    # Assert
    assert result == added_student

    # Validation
    mock_add_student.assert_called_with(new_student)


# ─── Can't add_student with invalid ───────────────────────────────────────
@patch("app.service.db.add_student")
def test_add_student_negative(mock_add_student: Mock):
    # Arrange
    student = {"name": "Amir", "age": 17}

    # Act + Assert
    with pytest.raises(ServiceError) as exc_info:
        service.add_student(student)

    assert "age is out of range" in str(exc_info.value)

    # Validation
    mock_add_student.assert_not_called()



@pytest.mark.parametrize(
    "student",
    [
        {"name": "Amir", "age": 17},   # צעיר מדי
        {"name": "Amir", "age": 121},  # מבוגר מדי
        {"name": "", "age": 25},       # שם ריק
        {"name": "A", "age": 25},      # שם קצר מדי
    ],
    ids=[
        "too young",
        "too old",
        "empty name",
        "name too short"
    ]
)
@patch("app.service.db.add_student")
def test_add_student_negative(mock_add_student: Mock, student):
    # Act + Assert
    with pytest.raises(ServiceError):
        service.add_student(student)

    # Validation
    mock_add_student.assert_not_called()


# Update Student
@patch("app.service.db.update_student")
def test_update_student_positive(mock_update_student: Mock):
    # Arrange
    updated_data = {"id": 1, "name": "Amir", "age": 25}  # New Data
    db_response = {"id": 1, "name": "Amir", "age": 25}

    mock_update_student.return_value = db_response

    # Act
    result = service.update_student(updated_data)

    # Assert
    assert result["age"] == 25

    # Validation
    mock_update_student.assert_called_with(updated_data)


# Delete Student
@patch("app.service.db.delete_student")
def test_delete_student_positive(mock_delete_student: Mock):
    # Arrange
    student_id = 1
    mock_delete_student.return_value = None

    # Act
    result = service.delete_student(student_id)

    # Assert
    assert result is None

    # Validation
    mock_delete_student.assert_called_with(student_id)
