import json
import pytest
from storage import save_students,load_students
from exceptions import StudentDataError

SAMPLE = [{"name":"张三","age":18,"score":95}]

def test_save_create_file(tmp_path):
    #`tmp_path` 是 pytest 内置 fixture：自动给你一个临时文件夹，测试跑完自动删掉，不会污染你真实文件。
    f = tmp_path / "student.json"  #在临时目录下构建路径对象
    save_students(SAMPLE,f)
    assert f.exists() and "张三" in f.read_text(encoding="utf-8")

def test_load_vaild_json(tmp_path):
    f = tmp_path / "student.json"
    f.write_text(json.dumps(SAMPLE,ensure_ascii=False),encoding="utf-8")
    assert load_students(f) == SAMPLE

def test_load_missing_file(tmp_path):
    assert load_students(tmp_path/"none.json") == []

def test_load_broken_json(tmp_path):
    f = tmp_path / "bad.json"
    f.write_text("{坏数据",encoding = "utf-8")
    #pytest 的断言写法：期望这一块代码抛出指定异常；如果不抛，测试失败。
    with pytest.raises(StudentDataError):
        load_students(f)

def test_roundtrip(tmp_path):
    f = tmp_path / "round.json"
    save_students(SAMPLE,f)
    assert load_students(f) == SAMPLE