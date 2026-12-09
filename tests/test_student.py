import pytest
from student_service import (add_student, find_student, update_student,
                             delete_student, calculate_average)
from exceptions import StudentDataError

@pytest.fixture
def students():
    return []

def test_add(students):
    add_student(students, "张三", 20, 90)
    assert students == [{"name": "张三", "age": 20, "score": 90}]

def test_find(students):
    add_student(students, "李四", 21, 88)
    assert find_student(students, "李四")["score"] == 88
    assert find_student(students, " nobody ") is None

def test_update_score(students):
    add_student(students, "王五", 22, 70)
    assert update_student(students, "王五", score=95) is True
    assert find_student(students, "王五")["score"] == 95
    assert update_student(students, "不存在", score=1) is False

def test_delete(students):
    add_student(students, "赵六", 19, 80)
    assert delete_student(students, "赵六") is True
    assert students == []
    assert delete_student(students, "赵六") is False

def test_average(students):
    assert calculate_average(students) is None
    add_student(students, "A", 20, 80)
    add_student(students, "B", 20, 90)
    assert calculate_average(students) == 85

def test_empty_list(students):
    assert find_student(students, "任何人") is None
    assert calculate_average(students) is None

def test_invalid_field(students):
    add_student(students, "张三", 20, 90)
    update_student(students, "张三", height=180)
    assert "height" not in find_student(students, "张三")
