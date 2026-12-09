from typing import List,Dict,Optional
from logging import getLogger

logger = getLogger(__name__)

def add_student(students:List[Dict],name:str,age:int,score:int=0) -> None:
    students.append({"name":name,"age":age,"score":score})
    logger.info("添加学生信息成功")

def find_student(students:List[Dict],name:str) -> Optional[Dict]:
    for stu in students:
        if stu["name"] == name:
            return stu
    return None

def update_student(students:List[Dict],name:str,**kwargs) -> bool:
    stu = find_student(students,name)
    if stu is None:
        return False

    allowed_keys = {"name","age","score"}

    for k,v in kwargs.items():  #`k` 就是键（`score` / `height`），`v` 就是对应的值（`95` / `180`）
        if k in allowed_keys:
            stu[k] = v
            logger.info("已更新对应学生信息")
        else:
            logger.warning("忽略非法字段 %s", k)

    return True

def delete_student(students:List[Dict],name:str):
    for idx,stu in enumerate(students):  #`enumerate`返回顺序是 `(索引,元素)`
        if stu["name"] == name:
            del students[idx]
            logger.info("删除学生信息成功！")
            return True
    logger.info("删除失败")
    return False

def calculate_average(students:List[Dict]) -> Optional[float]:
    total = 0
    count = 0
    for stu in students:
        if stu["score"] is not None:
            total += stu["score"]
            count += 1
    if count == 0:
        return None
    return total / count

def sort_students(students:List[Dict],reverse:bool=False) -> List[Dict]:
    return sorted(students,key = lambda s:s["score"],reverse = reverse)


if __name__ == "__main__":
    student_list = []
    add_student(student_list, "张三", 22)
    add_student(student_list, "李四", 23, score=90)

    print(find_student(student_list, "张三"))

    # 合法更新
    update_student(student_list, "张三", score=95, age=23)
    # height 不在白名单，不会生效
    update_student(student_list, "张三", height=180)

    print("平均：", calculate_average(student_list))
    print("降序：", sort_students(student_list, reverse=True))

    delete_student(student_list, "李四")
    print(student_list)

def get_score_level(score: int) -> str:
    if score >= 90:
        return "优秀"
    elif score >= 80:
        return "良好"
    elif score >= 60:
        return "及格"
    else:
        return "不及格"

#version2