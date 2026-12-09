# 要求：
# - 记录学生添加、删除和修改操作。
# - 记录文件读取和保存操作。
# - 错误发生时记录异常信息。
# - 日志写入 app.log。
# - 日志包含时间、等级和具体信息。
# 建议在 main.py 中统一配置日志，各模块使用自己的 Logger。
import logging
from storage import load_students,save_students
from exceptions import StudentDataError
from student_service import(
    add_student,
    find_student,
    update_student,
    delete_student,
    calculate_average,
    sort_students
)

logging.basicConfig(
    filename="app.log",
    level=logging.INFO,  #`INFO` 以及比它更严重（WARNING、ERROR、CRITICAL）的日志才会输出；`DEBUG` 会被过滤掉。
    encoding="utf-8",
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
#     定义每一行日志长什么样：
# - `%(asctime)s`：日志发生的时间
# - `%(levelname)s`：日志等级（INFO / ERROR 等）
# - `%(name)s`：logger 的名字
# - `%(message)s`：你自己传入的日志内容
    )
logger = logging.getLogger(__name__)

DATA_FILE = "students.json"

def main():
    try:
        students = load_students(DATA_FILE)
    except StudentDataError as e:
        logger.error("加载失败：%s",e)
        print(f"数据文件损坏，已停止：{e}")
        return
    
    if not students:
        students = [
            {"name": "张三", "age": 22, "score": 85},
            {"name": "李四", "age": 23, "score": 92},
            {"name": "王五", "age": 21, "score": 76}
        ]

    print("===== 初始学生列表 =====")
    print(students)

    #1.添加学生
    add_student(students,"赵六",18,98)
    print(students)

    #2。查询学生
    print(find_student(students,"李四"))

    #3.更新学生信息
    update_student(students,"张三",age=18,score=77)
    print(find_student(students,"张三"))

    #4.删除学生
    delete_student(students,"王五")
    print(students)

    #5.计算平均分
    avg = calculate_average(students)
    print(avg)

    #6.排序
    sorted_stu = sort_students(students,reverse=True)
    print(sorted_stu)

    try:
        save_students(students, DATA_FILE)
    except OSError as e:
        logger.exception("保存失败")
        print(f"保存失败：{e}")


if __name__ == '__main__':
    main()