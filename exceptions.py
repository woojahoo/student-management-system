# 在 exceptions.py 中实现：
# class StudentDataError(Exception):
#     pass

# 当 JSON 文件损坏或数据内容不合法时，可以使用这个异常向上层传递错误信息。

# 注意：不要把所有错误都转换成 StudentDataError。例如文件权限问题应该保留其对应的异常类型。

class StudentDataError(Exception):
    """学生数据文件损坏或内容不合法时抛出。"""